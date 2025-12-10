import json
import os
from datetime import datetime

from pyspark.sql import SparkSession, functions as F
from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    DoubleType,
    TimestampType,
)


def main() -> None:
    bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    energy_topic = os.getenv("KAFKA_ENERGY_TOPIC", "energy.events")
    weather_topic = os.getenv("KAFKA_WEATHER_TOPIC", "weather.events")
    output_topic = os.getenv("MODEL_INFERENCE_TOPIC", "model.inference")
    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    mongo_db = os.getenv("MONGO_DB", "energy")
    feature_collection = os.getenv("FEATURE_COLLECTION", "features")

    spark = (
        SparkSession.builder.appName("DecentralizedEnergyForecastingPipeline")
        .config("spark.mongodb.output.uri", f"{mongo_uri}/{mongo_db}.{feature_collection}")
        .getOrCreate()
    )

    schema = StructType(
        [
            StructField("asset_id", StringType()),
            StructField("timestamp", TimestampType()),
            StructField("power_kw", DoubleType()),
            StructField("voltage", DoubleType()),
            StructField("temperature", DoubleType()),
        ]
    )

    kafka_options = {
        "kafka.bootstrap.servers": bootstrap_servers,
        "startingOffsets": "latest",
        "failOnDataLoss": "false",
    }

    energy_stream = (
        spark.readStream.format("kafka")
        .options(**kafka_options)
        .option("subscribe", energy_topic)
        .load()
        .selectExpr("CAST(value AS STRING)")
    )

    parsed = energy_stream.select(F.from_json("value", schema).alias("data")).select("data.*")

    windowed = (
        parsed.withWatermark("timestamp", "10 minutes")
        .groupBy("asset_id", F.window("timestamp", "15 minutes"))
        .agg(
            F.avg("power_kw").alias("avg_power_kw"),
            F.avg("voltage").alias("avg_voltage"),
            F.avg("temperature").alias("avg_temperature"),
            F.stddev("power_kw").alias("std_power_kw"),
        )
        .withColumn("ts", F.col("window.end"))
        .drop("window")
    )

    query = (
        windowed.writeStream.foreachBatch(lambda df, _: process_batch(df, spark, output_topic, mongo_db, feature_collection, kafka_options))
        .outputMode("update")
        .start()
    )

    query.awaitTermination()


def process_batch(df, spark, output_topic, mongo_db, feature_collection, kafka_options):
    if df.count() == 0:
        return
    df.write.format("mongodb").mode("append").option("collection", feature_collection).save()

    rows = [json.dumps(to_serializable(row)) for row in df.toLocalIterator()]
    if not rows:
        return
    producer_df = spark.createDataFrame(rows, "string").selectExpr("value as value")
    (
        producer_df.write.format("kafka")
        .options(**kafka_options)
        .option("topic", output_topic)
        .save()
    )


def to_serializable(row):
    return {
        "asset_id": row.asset_id,
        "timestamp": row.ts.isoformat(),
        "features": [row.avg_power_kw, row.avg_voltage, row.avg_temperature, row.std_power_kw or 0.0],
    }


if __name__ == "__main__":
    main()
