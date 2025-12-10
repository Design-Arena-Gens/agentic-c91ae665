import asyncio
import hashlib
import logging
from typing import Any, Dict, Optional

from web3 import Web3
from web3.middleware import geth_poa_middleware

from app.core.config import get_settings

logger = logging.getLogger(__name__)


class BlockchainService:
    def __init__(self) -> None:
        settings = get_settings()
        self.web3 = Web3(Web3.HTTPProvider(settings.blockchain_rpc_url))
        self.web3.middleware_onion.inject(geth_poa_middleware, layer=0)
        self.account = self.web3.eth.account.from_key(settings.blockchain_private_key)
        self.contract_address = Web3.to_checksum_address(settings.blockchain_contract_address)
        self.contract = self._load_contract()

    def _load_contract(self):
        # Placeholder ABI for hash registry contract
        abi = [
            {
                "inputs": [
                    {"internalType": "bytes32", "name": "forecastHash", "type": "bytes32"},
                    {"internalType": "string", "name": "metadata", "type": "string"},
                ],
                "name": "recordForecast",
                "outputs": [],
                "stateMutability": "nonpayable",
                "type": "function",
            }
        ]
        return self.web3.eth.contract(address=self.contract_address, abi=abi)

    @staticmethod
    def digest_forecast(payload: Dict[str, Any]) -> str:
        serialized = str(sorted(payload.items())).encode("utf-8")
        return hashlib.sha256(serialized).hexdigest()

    async def notarize(self, payload: Dict[str, Any]) -> Optional[str]:
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(None, self._send_transaction, payload)

    def _send_transaction(self, payload: Dict[str, Any]) -> Optional[str]:
        digest = self.digest_forecast(payload)
        try:
            nonce = self.web3.eth.get_transaction_count(self.account.address)
            txn = self.contract.functions.recordForecast(
                Web3.to_bytes(hexstr=digest), payload.get("metadata", "")
            ).build_transaction(
                {
                    "chainId": self.web3.eth.chain_id,
                    "gas": 300000,
                    "gasPrice": self.web3.to_wei("2", "gwei"),
                    "nonce": nonce,
                }
            )
            signed = self.account.sign_transaction(txn)
            tx_hash = self.web3.eth.send_raw_transaction(signed.rawTransaction)
            receipt = self.web3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
            logger.info("Blockchain receipt: %s", receipt.transactionHash.hex())
            return receipt.transactionHash.hex()
        except Exception as exc:
            logger.exception("Blockchain notarization failed: %s", exc)
            return None

    def notarize_sync(self, payload: Dict[str, Any]) -> Optional[str]:
        return self._send_transaction(payload)
