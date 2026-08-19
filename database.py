import requests
from config import TOKEN
import json


INFLUX_URL = "http://localhost:8181"
DATABASE = "sensors"
TEMPERATURE_CACHE = "temperature_cache.json"
TDS_CACHE = "tds_cache.json"

def write_temperature(temperature):
    url = f"{INFLUX_URL}/api/v3/write_lp"

    headers={
        "Authorization": f"Bearer {TOKEN}" 
    }

    params = {
        "db": DATABASE,
        "precision": "auto",
        "format": "jsonl"
    }

    data_raw = f"fishtank,sensor=DS18B20 temperature={temperature}"

    response = requests.post(url,headers=headers,params=params,data=data_raw)

    if response.status_code == 204:
        print("write successful")
    else:
        print("Error ", response.status_code) #provides the return code from API request
        print(response.text) # prevents me having to go back to documentation

def query_temperature():
    url = f"{INFLUX_URL}/api/v3/query_sql"
    headers = {
        "Authorization": f"Bearer {TOKEN}"
    }

    params = {
        "db": DATABASE,
        "q": "SELECT * FROM fishtank WHERE sensor=\'DS18B20\' ORDER BY time DESC",
        "format": "jsonl"
    }
    print("querying data")
    response = requests.get(url,headers=headers, params=params)

    if response.status_code == 200:
        print(response.text)
    else:
        print("Error ", response.status_code)
        print(response.text)
        return []

    return response

def write_tds(ppm):
    url = f"{INFLUX_URL}/api/v3/write_lp"

    headers={
        "Authorization": f"Bearer {TOKEN}" 
    }

    params = {
        "db": DATABASE,
        "precision": "auto",
        "format": "jsonl"
    }

    data_raw = f"fishtank,sensor=DS18B20 temperature={ppm}"

    response = requests.post(url,headers=headers,params=params,data=data_raw)

    if response.status_code == 204:
        print("write successful")
    else:
        print("Error ", response.status_code) #provides the return code from API request
        print(response.text) # prevents me having to go back to documentation
    
def save_cache(response, file_cache):
    data = []
    for line in response.splitlines():
        data.append(json.loads(line))

    with open(file_cache, "w") as file:
        json.dump(data, file, indent=4)



#test code
if __name__ == "__main__":
    write_temperature(27)
    response = query_temperature()
    save_cache(response=response.text, file_cache=TEMPERATURE_CACHE)