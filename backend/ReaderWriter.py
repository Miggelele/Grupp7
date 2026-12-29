import json
from backend.visitSweden import searchEvent

""" 
    Uhhh, här är rätt mycket att förklara egentligen, en del av det tänker jag säger sig själv.
    Men lite Pyton lärdomar (finns en TLDR om du vill skippa detta) som kan vara intressanta.
    "with" är en "context manager" vilket basically ser till att filen stängs automatiskt när vi är färdiga med den. ÄVEN om något skulle gå fel.
    "W" Står för "write mode" vilket betyder att vi vill skriva till vår fil.
    json.dump är en metod från JSON biblioteket som sparar (data) vi fått med i filen vi vill spara den till.
    ensure:ascii = false gör att tecken som t.e.x å,ä,ö sparas som tecken och inte Unicode-koder.
    indent är mängden indenteringar, jag bara valde 4 för jag har för mig att det är standarden.
    Notera att "file" är typ ett objekt, som vi deklarerade ovanför. "as file" Medans filename är endast adressen.
    
    Author: Jim
"""
def writeData(data, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

""" 
    Den här metoden är för att läsa datan vi har sparat istället. Den öppnar filen genom filnamnet.
    "r" står för read, allt annat är precis som innan i första raden.
    Därefter sparar vi allting i filen till variabeln "data" så vi har det lokalt.
    Detta är lite fusk, eftersom vi vet inte exakt vad json.load gör.
    Men det kan antagas att json går igenom all text i filen och sparar det i variabeln-
    det lite coola med Python är att den automatiskt omvandlar JSON innehållet till Python datatypen och "data" anpassas automatiskt till den datatypen.
    Därefter kan vi returnera data variabeln.
"""
def readData(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)
        return data


"""
    Likadan som readData i början, men vi använder "line" för att bara läsa första linjen av filen.
    Därefter skapar vi vår nyckel, .split är för att vi vill ignorera allt innan = tecknet.
    [1] är för att vår nyckel kommer delas upp i allt innan = och allt efter (dvs [0] och [1].)
    och med [1] så väljer vi allt efter =.
    .strip() är för att ta bort tomrader (om du eventuellt lagt till ett mellanslag eller dylikt.)
    Author: Jim
"""
def readAPIKey(filename):
    with open(filename, "r", encoding="utf-8") as file:
        line = file.readline()
        apiKey = line.split("=")[1].strip()
        return apiKey

"""
    Gjord för att testa att det jag gjort går och fungerar som jag vill!
    "Dummy data" är vad jag i princip menar med denna kod.
    Den kommer att användas när vi kör filen själv, återigen "if __name__ = "__main__" som förklarat i visitSweden.'
    Blivit utkommenterad för jag testat så att det fungerar. Har även skapat en ordentlig JSON fil vi får in från visitSweden.
    Author: Jim
"""
##if __name__ == "__main__":
  ##  testData = searchEvent()
   ## writeData(testData, "visitSwedenDummyData.json")
    ##print(readData(""))

