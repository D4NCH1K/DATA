import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://www.worldometers.info/world-population/population-by-country/"

def get_population_data():
    page = requests.get(URL)

    if page.status_code != 200:
        raise Exception("Page not found")

    soup = BeautifulSoup(page.content, 'html.parser')
    table = soup.find('table')

    if table is None:
        raise Exception("Table not found")

    rows = table.find_all('tr')

    countries = []

    for row in rows:
        cols = row.find_all('td')

        if len(cols) < 10:
            continue

        country_data = {
            "country": cols[1].text.strip(),
            "population": cols[2].text.strip(),
            "gdp": cols[3].text.strip(),
        }

        countries.append(country_data)

    return countries

data = get_population_data()

df = pd.DataFrame(data)
df.to_csv("countries.csv", index=False)

print(df.head())