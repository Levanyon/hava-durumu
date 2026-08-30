import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=36.58&longitude=36.17&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

cevap = requests.get(url)

sicaklik = cevap.json()["current"]["temperature_2m"]
ruzgar = cevap.json()["current"]["wind_speed_10m"]
nem = cevap.json()["current"]["relative_humidity_2m"]

print(f"iskenderunda hava sicakligi: {sicaklik}°C\niskenderunda ruzgar hizi: {ruzgar} km/h\niskenderunda nem orani: {nem}%")

print(cevap.status_code)