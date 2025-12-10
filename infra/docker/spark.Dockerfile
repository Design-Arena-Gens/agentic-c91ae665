FROM bitnami/spark:3.5

USER root
COPY spark_pipeline /opt/pipeline
USER 1001

ENTRYPOINT ["/opt/bitnami/scripts/spark/entrypoint.sh"]
CMD [ "spark-submit", "/opt/pipeline/main.py" ]
