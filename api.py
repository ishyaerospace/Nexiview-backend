from fastapi import FastAPI
import json
TEMPERATURE_CACHE = "temperature_cache.json"
TDS_CACHE = "tds_cache.json"

app = FastAPI()

@app.get("/temperature")
def get_temperature():
    with open(TEMPERATURE_CACHE, "r") as file:
        data =json.load(file)

    return data

@app.get("/ppm")
def get_ppm():
    with open(TDS_CACHE, "r") as file:
        data = json.load(file)

    return data