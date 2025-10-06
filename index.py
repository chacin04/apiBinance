from info_market.price import ticker_price
from actions.compra import compraMarket
from info_acount.balance import info_account_amount
from info_market.history_price import history_price

import json

# check = ticker_price("BNBUSDT")
# check =  compraMarket("BNBUSDT",cantidad=10)
check = history_price("BNBUSDT", "1h")
# check = info_account_amount()

# check = ""

# print(json.dumps(check, indent=4))
print(check)
