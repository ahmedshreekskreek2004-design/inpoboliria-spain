
from flask import Flask, render_template, request
import data
import charts

app = Flask(__name__)


@app.route("/")
def home():

    province = request.args.get("province")
    year = request.args.get("year")
    regime = request.args.get("regime")

    properties = data.filter_properties(province, year)

    provinces = data.get_provinces()
    años = data.get_years()
    max_price, min_price, average_price, location_name = data.get_price_statistics(
    province, year
    
)
    yearly_averages, location_name = data.get_yearly_averages(province, regime)
    chart_path = charts.create_chart(yearly_averages, location_name)

    return render_template(
        "index.html",
        properties=properties,
        provinces=provinces,
        años=años,
        max_price=max_price,
    min_price=min_price,
    average_price=average_price,
    location_name=location_name,
    chart_path=chart_path,
    )


app.run(debug=True)
