
# Analyzing Historical Stock/Revenue Data and Building a Dashboard
# Tesla and GameStop Analysis

import yfinance as yf
import pandas as pd
import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

# -----------------------------
# Tesla Stock Data
# -----------------------------
tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="max")
tesla_data.reset_index(inplace=True)

print("First five rows of Tesla stock data:")
print(tesla_data.head())

# -----------------------------
# Tesla Revenue Data (Web Scraping)
# -----------------------------
url = "https://www.macrotrends.net/stocks/charts/TSLA/tesla/revenue"
html_data = requests.get(url).text
soup = BeautifulSoup(html_data, "html.parser")

tesla_revenue = pd.DataFrame(columns=["Date", "Revenue"])

for row in soup.find_all("tbody")[1].find_all("tr"):
    col = row.find_all("td")
    date = col[0].text
    revenue = col[1].text.replace("$", "").replace(",", "")
    tesla_revenue = tesla_revenue.append({"Date": date, "Revenue": revenue}, ignore_index=True)

print("\nLast five rows of Tesla revenue data:")
print(tesla_revenue.tail())

# -----------------------------
# GameStop Stock Data
# -----------------------------
gme = yf.Ticker("GME")
gme_data = gme.history(period="max")
gme_data.reset_index(inplace=True)

print("\nFirst five rows of GameStop stock data:")
print(gme_data.head())

# -----------------------------
# GameStop Revenue Data (Web Scraping)
# -----------------------------
url = "https://www.macrotrends.net/stocks/charts/GME/gamestop/revenue"
html_data = requests.get(url).text
soup = BeautifulSoup(html_data, "html.parser")

gme_revenue = pd.DataFrame(columns=["Date", "Revenue"])

for row in soup.find_all("tbody")[1].find_all("tr"):
    col = row.find_all("td")
    date = col[0].text
    revenue = col[1].text.replace("$", "").replace(",", "")
    gme_revenue = gme_revenue.append({"Date": date, "Revenue": revenue}, ignore_index=True)

print("\nLast five rows of GameStop revenue data:")
print(gme_revenue.tail())

# -----------------------------
# Graphs for Tesla
# -----------------------------
tesla_data['Date'] = pd.to_datetime(tesla_data['Date'])
tesla_revenue['Date'] = pd.to_datetime(tesla_revenue['Date'])
tesla_revenue['Revenue'] = pd.to_numeric(tesla_revenue['Revenue'])

plt.figure()
plt.plot(tesla_data['Date'], tesla_data['Close'])
plt.title("Tesla Stock Price")
plt.xlabel("Date")
plt.ylabel("Close Price")
plt.show()

plt.figure()
plt.plot(tesla_revenue['Date'], tesla_revenue['Revenue'])
plt.title("Tesla Revenue")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.show()

# -----------------------------
# Graphs for GameStop
# -----------------------------
gme_data['Date'] = pd.to_datetime(gme_data['Date'])
gme_revenue['Date'] = pd.to_datetime(gme_revenue['Date'])
gme_revenue['Revenue'] = pd.to_numeric(gme_revenue['Revenue'])

plt.figure()
plt.plot(gme_data['Date'], gme_data['Close'])
plt.title("GameStop Stock Price")
plt.xlabel("Date")
plt.ylabel("Close Price")
plt.show()

plt.figure()
plt.plot(gme_revenue['Date'], gme_revenue['Revenue'])
plt.title("GameStop Revenue")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.show()
