from librerias.binance import binanceSpot
import logging
import datetime

def history_price(symbolParams: str = "BTCUSDT", interval: str = "1d"):
    try:
        response = binanceSpot.rest_api.klines(symbol=symbolParams, interval=interval,limit=500).data()

        # [
        #     [
        #         1499040000000,      // Open time
        #         "0.01634790",       // Open
        #         "0.80000000",       // High
        #         "0.01575800",       // Low
        #         "0.01577100",       // Close
        #         "148976.11427815",  // Volume
        #         1499644799999,      // Close time
        #         "2434.19055334",    // Quote asset volume
        #         308,                // Number of trades
        #         "1756.87402397",    // Taker buy base asset volume
        #         "28.46694368",      // Taker buy quote asset volume
        #         "17928899.62484339" // Ignore.
        #     ]
        # ]

        contenedor=[]

        for i in response:
            dato_fecha = datetime.datetime.fromtimestamp(i[0]/1000).strftime("%Y-%m-%d %H:%M:%S")
            precio_cierre= float(i[4])
            contenedor.append({"fecha": dato_fecha, "precio": precio_cierre})

        return contenedor

    except Exception as e:
        logging.error(f"history_price() error: {e}")
        return None

if __name__ == "__main__":
    print(history_price("BNBUSDT"))