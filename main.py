import os
import requests
from twilio.rest import Client

api_key = os.environ["API_KEY"]
account_sid = os.environ["ACCOUNT_SID"]
auth_token = os.environ["AUTH_TOKEN"]

parameters = {"lat": 28.56258969706203,
              "lon": 77.20842398626328,
              "appid": api_key,
              "cnt": 4}

response = requests.get(url="https://api.openweathermap.org/data/2.5/forecast", params=parameters)
response.raise_for_status()

weather_data = response.json()

weather_id = weather_data["list"][0]["weather"][0]["id"]


will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if condition_code < 700:
        will_rain = True
if will_rain:
    client = Client(account_sid, auth_token)

    message = client.messages.create(
        body="It's going to rain today. Remember to bring an umbrella ☔",
        from_="whatsapp:+14155238886",
        to="whatsapp:+919319137778",
    )

    print(message.body)
