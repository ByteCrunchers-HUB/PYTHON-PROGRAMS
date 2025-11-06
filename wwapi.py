import json
import requests
import urllib3

city=input("enter the city name")
api_url="https://catfact.ninja/fact"

get_serv_info=requests.get(api_url+city)
print(get_serv_info)
