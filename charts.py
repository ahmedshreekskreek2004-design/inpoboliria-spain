import matplotlib.pyplot as plt

def create_chart(yearly_averages, location_name):


    years = yearly_averages.index
    prices = yearly_averages.values
    plt.figure(figsize=(10, 5))

    plt.plot(years, prices, marker="o")

    plt.title(f"Property Prices Over 10 Years in {location_name}")
    plt.xlabel("Year")
    plt.ylabel("Average Price")

    plt.grid(True)
    plt.savefig("static/images/prices.png")

    plt.close()

    return "images/prices.png"