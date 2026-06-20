import requests
from twilio.rest import Client

api_key = "5c04e3bb09cfba6acd01357513f1ef1e"
twilio_recovery_code = "1A5FLR3342GR3NRKMPRYHCYL"
account_sid = "ACf3d9202f050550a1d5ac48f41b67c823"
auth_token = "3afa977dce51280c7697f16b1647b83a"

parameters = {"lat": 28.632429,
              "lon": 77.218788,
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
