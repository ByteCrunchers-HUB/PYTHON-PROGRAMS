import requests

latitude = input("Enter latitude: ")
longitude = input("Enter longitude: ")
api_key = "656b7b78702206d915bd36f116f82967"
api_url = f"https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&appid={api_key}"

response = requests.get(api_url)

if response.status_code == 200:
    data = response.json()
    print("Weather data:", data)
else:
    print("Error:", response.status_code, response.text)
if 'main' in data and 'temp' in data['main']:
    temperature_kelvin = data['main']['temp']
    temperature_celsius = temperature_kelvin - 273.15
    print(f"Temperature in Celsius: {temperature_celsius:.2f}°C")

if 'weather' in data and len(data['weather']) > 0 and 'description' in data['weather'][0]:
    weather_type = data['weather'][0]['description']
    print(f"Weather type: {weather_type}")
