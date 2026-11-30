
import plotly.express as px
import pandas as pd
import json
import os


PROVINCE_NAME_ALIASES = {
    "A Coruña": "Coruña, A",
    "Alacant/Alicante": "Alicante/Alacant",
    "Bizkaia/Vizcaya": "Bizkaia",
    "Castelló/Castellón": "Castellón/Castelló",
    "Gipuzkoa/Guipúzcoa": "Gipuzkoa",
    "Illes Balears": "Balears, Illes",
    "La Rioja": "Rioja, La",
    "Las Palmas": "Palmas, Las",
    "Santa Cruz De Tenerife": "Santa Cruz de Tenerife",
    "València/Valencia": "Valencia/València",
}


def create_spain_map(properties):

    df = pd.DataFrame(properties)

    df["Valor"] = pd.to_numeric(
        df["Valor"], errors="coerce"
    )

    province_prices = (
        df.groupby("Provincia")["Valor"]
        .mean()
        .reset_index()
    )

    geojson_path = os.path.join(
        os.path.dirname(__file__),
        "static",
        "spain-provinces.geojson"
    )

    with open(geojson_path, encoding="utf-8") as file:
        geojson = json.load(file)

    for feature in geojson["features"]:
        name = feature.get("properties", {}).get("name")
        if name in PROVINCE_NAME_ALIASES:
            feature["properties"]["name"] = PROVINCE_NAME_ALIASES[name]

    fig = px.choropleth(
        province_prices,
        geojson=geojson,
        locations="Provincia",
        featureidkey="properties.name",
        color="Valor",
        hover_name="Provincia",
        color_continuous_scale="RdYlGn_r"
    )

    fig.update_geos(
        fitbounds="locations",
        visible=False
    )

    fig.update_layout(
        height=600,
        margin=dict(l=0, r=0, t=20, b=0),
        clickmode="event+select"
    )

    return fig.to_html(
        full_html=False,
        include_plotlyjs="cdn",
        div_id="spain-map"
    )
