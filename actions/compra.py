
from librerias.binance import binanceSpot

def compraMarket(symbolParams: str = "BNBUSDT", cantidad: float = 0):
    try:
        order = binanceSpot.rest_api.new_order(
            symbol=symbolParams,
            side="BUY",
            type="MARKET",
            quote_order_qty=cantidad # ← USDT a gastar
        )
        print("Compra ejecutada ✅ ID:", order.data().order_id)
        return True
    except Exception as e:
        print("Compra fallida ❌ Error:", e)
        return False