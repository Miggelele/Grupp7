import requests

"""Denna metod ska anropas från APIHandler om jag förstår det rätt. 
Metoden tar in namn (änsålänge, ska anropas med address beroden på vad frontend ger mig), 
och gör ett https anrop om events med den namnen, begrännsar det till 5 resultat för det finns extremt många events. 
Metoden tar då reda på ContextId och entryId, det är visitsweden uppdelning av område/kategori typ, och entry id är mer den exakta eventet. 
Sen anropar det metoden get event som hämtar det exakta eventet med hjälp av context och entry id // Erik"""

def searchEvent(eventName):
    url = "https://data.visitsweden.com/store/search"

    params = {
        "type": "solr",
        "query": f'public:true AND rdfType:http\\://schema.org/Event AND all:"{eventName}"',
        "limit": 5,
        "rdfFormat": "application/ld+json"
    }
    response = requests.get(url, params=params)

    print("Statuskod:", response.status_code)
    print("Anrops-URL:", response.url)
    print("API-svar:", response.text)

    if response.status_code != 200:
        return None

    result = response.json()

    events = result["resource"]["children"]

    if not events:
        return None

    contextId = events[0]["contextId"]
    entryId = events[0]["entryId"]

    return getEvent(contextId, entryId)


"""Denna metod hämtar själva eventet och ger massa meta data om eventet//Erik"""

def getEvent(contextId, entryId):
    url = f"https://data.visitsweden.com/store/{contextId}/metadata/{entryId}"
    parans = {
        "format": "application/ld+json"
    }

    response = requests.get(url, params=parans)

    if response.status_code == 200:
        return response.json()
    return None



event = searchEvent("Idrottsgala")
print(event)