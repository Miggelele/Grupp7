import requests
"""Hämtar själva värdet från informationen som kommer från visitsweden.
    API:et returnerar ibland information i JSON-LD-format. Det innebär att
    ett vanligt värde, exempelvis ett eventnamn, kan vara inbäddat i typ ett
    objekt med nyckeln "@value".

    Ett exempel: {"@value": "Musikfestivalen", "@language": "sv"}

    Metoden hämtar då ut "Musikfestivalen" istället för att returnera
    hela objektet.

    Om värdet istället är en referens med "@id" returneras referensen.
    Om värdet redan är ett vanligt värde returneras det direkt 
    Author: Erik"""
def getValue(value):
    if isinstance(value, dict):
        return value.get("@value") or value.get("@id")

    return value


"""Hittar och returnerar ett objekt som ett annat objekt hänvisar till.

   visitsweden använder referenser för att koppla ihop information.
   Ett event innehåller exempelvis inte alltid sin fullständiga adress
   eller sina koordinater direkt. Istället finns en referens till ett
   annat objekt i JSON-LD-grafen.

   Funktionen tar emot hela grafen och referensen till objektet.
   Den letar sedan igenom grafen efter ett objekt vars "@id" matchar
   referensens "@id".

   Om objektet hittas returneras det. Om referensen är ogiltig eller
   objektet inte hittas returneras en tom dictionary 
    Author: Erik"""
def getLinkedObject(graph, reference):
    if not isinstance(reference,dict):
        return {}

    referenceId = reference.get("@id")

    if not referenceId:
        return  {}

    for item in graph:
        if item.get("@id") == referenceId:
            return item

    return {}

"""Hämtar event från visitsweden och omvandlar informationen till
    en lista med eventobjekt som frontend kan använda.

    API:et innehåller information om många olika event. För att hämta
    alla event används paginering, vilket innebär att informationen
    hämtas i flera mindre omgångar istället för i en enda mega förfrågan.

    Variabeln 'limit' bestämmer egentligen bara hur många event som ska hämtas per
    förfrågan. 'offset' bestämmer var i resultatlistan nästa hämtning
    ska börja.

    Exempel:
        Första hämtningen: offset 0, event 1–100.
        Andra hämtningen: offset 100, event 101–200.
        Tredje hämtningen: offset 200, event 201–300. osv

    För varje event hämtas dess informationen, exempelvis:
        - Eventets namn.
        - Beskrivning och sammanfattning.
        - Start- och slutdatum.
        - Adress.
        - Latitud och longitud.
        - Bild.
        - Webbplats.

    Adress och koordinater kan ligga i separata objekt i JSON-LD-grafen.
    Därför används getLinkedObject() för att hitta dessa objekt och
    getValue() för att plocka ut själva värdena.

    Varje event får även ett unikt ID som skapas genom att kombinera
    contextId och entryId från API:et. Detta gör att frontend kan
    identifiera och koppla ihop rätt information med rätt event.

    Event utan adress eller koordinater sparas också i listan.
    Anledningen är att de fortfarande kan vara användbara i frontend,
    exempelvis i en lista över alla event, även om de inte kan visas
    som en pin på kartan.

    När en sida har hämtats kontrolleras hur många event API:et
    returnerade. Om färre event än limit returnerades finns det inga
    fler sidor att hämta och loopen avslutas.

    Om en fullständig sida returnerades ökas offset med limit och
    nästa sida hämtas.

    Om API:et returnerar ett fel avbryts hämtningen och de event som
    redan har hämtats returneras.

    Resultatet blir en lista med eventobjekt som backend kan skicka
    vidare till frontend. Frontend kan sedan använda koordinaterna
    för att skapa kartnålar och visa rätt eventinformation när en
    användare klickar på en nål 
    Author: Erik"""
def searchEvent():
    url = "https://data.visitsweden.com/store/search"

    limit = 100
    offset = 0
    allEvents = []

    while True:
        params = {
            "type": "solr",
            "query": "public:true AND rdfType:http\\://schema.org/Event",
            "limit": limit,
            "offset": offset,
            "rdfFormat": "application/ld+json"
        }

        response = requests.get(url, params=params)

        if response.status_code != 200:
            print("Fel vid hämtning:", response.status_code)
            return allEvents

        result = response.json()
        events = result.get("resource", {}).get("children", [])

        if not events:
            break

        for event in events:
            contextId = event.get("contextId")
            entryId = event.get("entryId")

            metadata = event.get("metadata", {})
            graph = metadata.get("@graph", [])

            eventData = next(
                (item for item in graph if item.get("@type") == "schema:Event"),
                None
            )

            if eventData is None:
                continue

            addressData = getLinkedObject(
                graph, eventData.get("schema:address")
            )
            geoData = getLinkedObject(
                graph, eventData.get("schema:geo")
            )

            name = getValue(eventData.get("schema:name"))
            description = getValue(eventData.get("schema:description"))
            abstract = getValue(eventData.get("schema:abstract"))
            startDate = getValue(eventData.get("schema:startDate"))
            endDate = getValue(eventData.get("schema:endDate"))

            street = getValue(addressData.get("schema:streetAddress"))
            city = getValue(addressData.get("schema:addressLocality"))
            country = getValue(addressData.get("schema:addressCountry"))

            latitude = getValue(geoData.get("schema:latitude"))
            longitude = getValue(geoData.get("schema:longitude"))

            image = getValue(eventData.get("schema:image"))
            website = getValue(eventData.get("schema:url"))

            addressParts = [street, city, country]
            address = ", ".join(
                str(part) for part in addressParts if part
            )

            if latitude is not None and longitude is not None:
                latitude = float(str(latitude).replace(",", "."))
                longitude = float(str(longitude).replace(",", "."))

            eventObject = {
                "id": f"{contextId}-{entryId}",
                "name": name,
                "description": description,
                "abstract": abstract,
                "startDate": startDate,
                "endDate": endDate,
                "address": address,
                "latitude": latitude,
                "longitude": longitude,
                "image": image,
                "website": website,
            }

            allEvents.append(eventObject)

        if len(events) < limit:
            break

        offset += limit
        print(f"Hämtade {len(events)} events. Offset: {offset}")
    return allEvents



""" If satsen under är för att kolla om filen körs direkt.
    Om filen körs direkt innebär det att __name__ == "__main__" är sant.
    Då kommer vi att hämta alla events och printa dem (såsom det är gjort nu).
    Detta är här just nu för att vi testar med ReaderWriter så att vi inte behöver göra för många API calls.
    
    TLDR:
    Basically kort och gott, det här hjälper förhindra att vi gör API-calls varje gång vi använder denna filen.
    Tack för mig.
    Author: Jim
"""
if __name__ == "__main__":
    events = searchEvent()

    print("Antal hämtade events:", len(events))

    for event in events:
        print(event)