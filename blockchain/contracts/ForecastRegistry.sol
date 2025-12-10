// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract ForecastRegistry {
    event ForecastRecorded(bytes32 indexed forecastHash, string metadata, address indexed recorder, uint256 recordedAt);

    mapping(bytes32 => address) public recordedBy;
    mapping(bytes32 => uint256) public recordedAt;

    function recordForecast(bytes32 forecastHash, string memory metadata) external {
        require(recordedBy[forecastHash] == address(0), "Forecast already recorded");
        recordedBy[forecastHash] = msg.sender;
        recordedAt[forecastHash] = block.timestamp;
        emit ForecastRecorded(forecastHash, metadata, msg.sender, block.timestamp);
    }
}
