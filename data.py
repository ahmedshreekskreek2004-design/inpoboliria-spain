
import pandas as pd

df = pd.read_csv("inmombeleria.csv", sep=";")

provinces = df["Provincia"].unique()
años = df["Año"].unique()


def get_provinces():
    return provinces


def get_years():
    return años


def filter_properties(province, year):

    result = df

    if province:
        result = result[result["Provincia"] == province]

    if year:
        result = result[result["Año"] == int(year)]

    result = result.sort_values(
    by="Año",
    ascending=True
)

    properties = result.to_dict(orient="records")

    


    return properties



def get_price_statistics(province, year):

    result = df

    if province:
        result = result[result["Provincia"] == province]
        location_name = province
    else:
        location_name = "Spain"

    if year:
        result = result[result["Año"] == int(year)]

    if result.empty:
        return None, None, None, location_name

    max_price = result["Valor"].max()
    min_price = result["Valor"].min()
    average_price = result["Valor"].mean()

    return max_price, min_price, average_price, location_name

def get_yearly_averages(province, regime):
    result = df

    if province:
            result = result[result["Provincia"] == province]
    

    if regime:
        result = result[result["Régimen"] == regime]

    if province:
        location_name = province
    else:
        location_name = "Spain"
    

    yearly_averages = result.groupby("Año")["Valor"].mean()
    return yearly_averages,location_name


