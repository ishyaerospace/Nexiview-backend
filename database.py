import requests
from config import TOKEN
INFLUX_URL = "http://localhost:8181"
DATABASE = "sensors"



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
        "q": "SELECT * FROM fishtank WHERE sensor=\'DS18B20\'",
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

    # write retrieved data to a json file
    ...


#test code
if __name__ == "__main__":
    write_temperature(27)
    query_temperature()