
import requests

from backend.ReaderWriter import readAPIKey

API_KEY = readAPIKey("../.env")

"""Denna metoden tar reda på själva hållpltasens ID, den gör lite olika kollar t.ex om det användaren skriver 
är en exakt match med vad hållplatsen faktiskt heter, sen så kollar det om det finns hållplatser som börjar på det användaren skrev.
sen beroende på vilkete vilkor som uppfylls retuneras det ID:et
Author: Erik"""
def getStopId(stopName):
    if not API_KEY:
        raise ValueError("API_KEY inte satt eller saknas")

    url = "https://api.resrobot.se/v2.1/location.name"

    params = {
        "input": stopName + "?",
        "format": "json",
        "lang": "sv",
        "maxNo": "10",
        "accessId": API_KEY
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    result = response.json()

    if "stopLocation" in result:
        stops = result.get("stopLocation", [])

        if isinstance(stops, dict):
            stops = [stops]

    else:
        stops = [
            item.get("stopLocation")
            for item in result.get("stopLocationOrCoordLocation", [])
            if item.get("stopLocation")
        ]

    if not stops:
        raise ValueError(f"Hittade inga hållplatser för: {stopName}")

    exactMatches = [
        stop for stop in stops
        if stop.get("name", "").casefold() == stopName.casefold()
    ]

    if len(exactMatches) == 1:
        return exactMatches[0].get("extId")

    if len(exactMatches) > 1:
        stopNames = [stop.get("name") for stop in exactMatches]
        raise ValueError(f"Flera exakta hållplatser matchar '{stopName}': {stopNames}")

    startWithMatches = [
        stop for stop in stops
        if stop.get("name", "").casefold().startswith(stopName.casefold())
    ]

    if len(startWithMatches) == 1:
        return startWithMatches[0].get("extId")

    if len(startWithMatches) > 1:
        stopNames = [stop.get("name") for stop in startWithMatches]
        raise ValueError(f"Flera hållplatser matchar '{stopName}': {stopNames}")

    raise ValueError(f"Ingen hållplats matchar: {stopName}")


"""Metoden hämtar resan till en punkt från en annan. numF = 6 är för att resrobot tillåter bara värden mellan 1 och 6
och det bestämmer hur många reseförslag som skickas tilbaka, jag tänker att man vill ha en hel del resor att titta på.
Author: Erik"""
def getTrips(startPoint, endPoint):

    if not API_KEY:
        raise ValueError("API_KEY inte satt eller saknas")

    url = "https://api.resrobot.se/v2.1/trip"

    params = {
        "originId": startPoint,
        "destId": endPoint,
        "numF": 6,
        "passlist": "true",
        "format": "json",
        "lang": "sv",
        "accessId": API_KEY
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    result = response.json()

    return result.get("Trip", [])