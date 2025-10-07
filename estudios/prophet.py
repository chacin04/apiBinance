import pandas as pd
from prophet import Prophet
from pydantic import BaseModel
import matplotlib.pyplot as plt
from  info_market.history_price import history_price


class ProphetModel(BaseModel):
    fecha: str
    precio: float

def predictProphet(symbolParams: str = "BTCUSDT"):

    listData = history_price(symbolParams=symbolParams, interval="1d")
    for item in listData:
        try:
            ProphetModel(**item)
        except Exception as e:
            print(f"Error validando item {item}: {e}")
            return None

    df = pd.DataFrame(listData)
    df["ds"] = pd.to_datetime(df["fecha"])
    df["y"] = df["precio"]

    df.dropna(inplace=True)

    model = Prophet(
        weekly_seasonality=True,
        yearly_seasonality=True,
        seasonality_prior_scale=0.90,
        seasonality_mode='multiplicative',
        changepoint_prior_scale = 0.09,
        interval_width = 0.8,
        changepoint_range= 1,
    )

    # con esto agrego dias festivos de USA
    model.add_country_holidays(country_name='US')

    model.fit(df)

    future = model.make_future_dataframe(periods=60, freq='D')
    forecast = model.predict(future)

    return forecast, model

def plot_prophet(forecast,model):
    # Crear la gráfica del forecast
    fig = model.plot(forecast)
    plt.title('Forecast con Prophet')
    plt.xlabel('Fecha')
    plt.ylabel('Precio')
    plt.grid(True, alpha=0.3)
    plt.show()


if __name__ == "__main__":
    forescast, model = predictProphet(symbolParams="LTCUSDT")
    plot_prophet(forecast=forescast,model=model)


