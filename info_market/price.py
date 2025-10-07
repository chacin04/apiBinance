import logging
from librerias.binance import binanceSpot


def ticker_price(symbolParams: str = "BTCUSDT"):
    try:
        response = binanceSpot.rest_api.ticker_price(symbol=symbolParams)
        

        data = response.data()
        return float(data.actual_instance.price)
    except Exception as e:
        logging.error(f"ticker_price() error: {e}")
        return None


if __name__ == "__main__":
    #test
    ticker_price("BNBUSDT")