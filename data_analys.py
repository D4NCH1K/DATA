import pandas as pd

data = pd.read_csv("countries.csv")


def get_countries(country):
    res = data[data["country"] == country]
    if res.empty:
        return f"Not found"
    return res.to_dict("records")[0]

def top5_population():
    res = data.sort_values("population", ascending=False)
    return res.head(5)[["country", "population"]]

def top5_by_continent(gdp):
    res = data[data["gdp"] == gdp]
    res.sort_values("gdp", ascending=False)
    return res.head(5)[["country", "population"]]


print(get_countries("India"))

print(top5_population())

print(top5_by_continent("India"))


