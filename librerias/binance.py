import os
import logging
from dotenv import load_dotenv
load_dotenv()

from binance_sdk_spot.spot import Spot, ConfigurationRestAPI, SPOT_REST_API_PROD_URL

# Configure logging
logging.basicConfig(level=logging.INFO)

# Create configuration for the REST API
configuration_rest_api = ConfigurationRestAPI(
    api_key=os.getenv("API_KEY", ""),
    api_secret=os.getenv("SECRET-KEY", ""),
    base_path=SPOT_REST_API_PROD_URL,
)

# Initialize Spot client
binanceSpot = Spot(config_rest_api=configuration_rest_api)

# RECORDAR QUE CADA LLAMADO PUEDO HACER UNA CONSULTA A SU RATE LIMITS PARA SABER CUANTOS LE QUEDAN A LA API
    # ejemplo:
        # response = binance.rest_api.ticker_price(symbol=symbolParams)
        # rate_limits = response.rate_limits
        # logging.info(f"ticker_price() rate limits: {rate_limits}")