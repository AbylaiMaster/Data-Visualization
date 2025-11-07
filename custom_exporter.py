from prometheus_client import start_http_server, Gauge, Counter
import requests
import time

weather_temperature_celsius = Gauge("weather_temperature_celsius", "Current temperature in Celsius")
weather_humidity_percent = Gauge("weather_humidity_percent", "Current humidity percentage")
exchange_usd_kzt = Gauge("exchange_usd_kzt", "USD to KZT exchange rate")
github_commits_last_hour = Counter("github_commits_last_hour", "Number of commits in repo last hour")
github_open_issues = Gauge("github_open_issues", "Number of open issues in GitHub repo")
nasa_apod_views = Counter("nasa_apod_views", "Number of views for NASA APOD image today")
air_quality_pm25 = Gauge("air_quality_pm25", "PM2.5 concentration")
air_quality_pm10 = Gauge("air_quality_pm10", "PM10 concentration")
covid_cases_last_day = Counter("covid_cases_last_day", "New COVID-19 cases per day")
bitcoin_price_usd = Gauge("bitcoin_price_usd", "Current Bitcoin price in USD")

OWM_API_KEY = "YOUR_OPENWEATHER_API_KEY"
CITY = "Almaty"
GITHUB_REPO = "octocat/Hello-World"
NASA_API_KEY = "DEMO_KEY"

def fetch_weather():
    r = requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={OWM_API_KEY}&units=metric").json()
    weather_temperature_celsius.set(r["main"]["temp"])
    weather_humidity_percent.set(r["main"]["humidity"])

def fetch_exchange():
    r = requests.get("https://api.exchangerate.host/latest?base=USD&symbols=KZT").json()
    exchange_usd_kzt.set(r["rates"]["KZT"])

def fetch_github():
    r = requests.get(f"https://api.github.com/repos/{GITHUB_REPO}/commits?per_page=100").json()
    github_commits_last_hour.inc(len(r))
    repo_info = requests.get(f"https://api.github.com/repos/{GITHUB_REPO}").json()
    github_open_issues.set(repo_info.get("open_issues_count", 0))

def fetch_nasa_apod():
    r = requests.get(f"https://api.nasa.gov/planetary/apod?api_key={NASA_API_KEY}").json()
    nasa_apod_views.inc(1)

def fetch_air_quality():
    r = requests.get(f"https://api.openaq.org/v2/latest?city={CITY}&parameter=pm25").json()
    if r.get("results"):
        air_quality_pm25.set(r["results"][0]["measurements"][0]["value"])
    r_pm10 = requests.get(f"https://api.openaq.org/v2/latest?city={CITY}&parameter=pm10").json()
    if r_pm10.get("results"):
        air_quality_pm10.set(r_pm10["results"][0]["measurements"][0]["value"])

def fetch_covid():
    r = requests.get("https://disease.sh/v3/covid-19/countries/KZ?strict=true").json()
    covid_cases_last_day.inc(r.get("todayCases", 0))

def fetch_bitcoin():
    r = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd").json()
    bitcoin_price_usd.set(r["bitcoin"]["usd"])

if __name__ == "__main__":
    start_http_server(8000)
    while True:
        try:
            fetch_weather()
            fetch_exchange()
            fetch_github()
            fetch_nasa_apod()
            fetch_air_quality()
            fetch_covid()
            fetch_bitcoin()
        except Exception as e:
            print("Error fetching metrics:", e)
        time.sleep(20)
