
from flask import Flask, render_template, request, jsonify
import data
import charts
import maps

app = Flask(__name__)


@app.route("/")
def home():

    province = request.args.get("province")
    year = request.args.get("year")
    regime = request.args.get("regime")

    properties = data.filter_properties(
        province, year
    )

    provinces = data.get_provinces()
    años = data.get_years()

    max_price, min_price, average_price, location_name = (
        data.get_price_statistics(province, year)
    )

    yearly_averages, location_name = (
        data.get_yearly_averages(province, regime)
    )

    chart_path = charts.create_chart(
        yearly_averages, location_name
    )

    all_properties = data.filter_properties(None, None)

    map_html = maps.create_spain_map(all_properties)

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
        map_html=map_html
    )



@app.route("/api/province/<path:province>")
def province_data(province):

    year = request.args.get("year")
    regime = request.args.get("regime")

    # 1. بيانات الجدول حسب المحافظة والسنة
    properties = data.filter_properties(province, year)

    if regime:
        properties = [
            p for p in properties
            if p["Régimen"] == regime
        ]

    # 2. الإحصائيات حسب المحافظة والسنة فقط
    max_price, min_price, average_price, location_name = (
        data.get_price_statistics(province, year)
    )

    # 3. بيانات الشارت حسب المحافظة ونوع العقار
    yearly_averages, chart_location = (
        data.get_yearly_averages(province, regime)
    )

    # 4. إنشاء صورة الشارت
    chart_path = charts.create_chart(
        yearly_averages, chart_location
    )

    # 5. تجهيز بيانات الشارت
    chart_data = {
        "years": yearly_averages.index.tolist(),
        "prices": yearly_averages.values.tolist()
    }

    # 6. إرسال النتائج إلى JavaScript
    return jsonify({
        "statistics": {
            "high": max_price,
            "average": average_price,
            "low": min_price,
            "location_name": location_name
        },
        "chart": chart_data,
        "chart_url": "/static/" + chart_path,
        "historical": properties,
        "selected_province": province
    })
if __name__ == "__main__":
    app.run(debug=True)
