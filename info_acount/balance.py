from librerias.binance import binanceSpot
import logging

def info_account_amount():
    try:
        resp = binanceSpot.rest_api.get_account().data()
        contenedor = []

        for b in resp.balances:
            free   = float(b.free)
            locked = float(b.locked)

            # Solo colocar la moneda a 0 si tiene alguno de ambos
            if free or locked:
                contenedor.append({"asset": b.asset, "free": free, "locked": locked})

        return contenedor
    except Exception as e:
        logging.error(f"info_account_amount() error: {e}")
        return None