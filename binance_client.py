import logging
from binance.client import Client
from config import API_KEY, API_SECRET, BASE_URL

def create_client():
    try:
        client = Client(API_KEY, API_SECRET)
        client.FUTURES_URL = BASE_URL
        logging.info("Connected to Binance Futures Testnet")
        return client
    except Exception as e:
        logging.error(f"Failed to create client: {e}")
        raise
