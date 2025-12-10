const hre = require("hardhat");

async function main() {
  const ForecastRegistry = await hre.ethers.getContractFactory("ForecastRegistry");
  const registry = await ForecastRegistry.deploy();
  await registry.waitForDeployment();
  console.log(`ForecastRegistry deployed to: ${registry.target}`);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
