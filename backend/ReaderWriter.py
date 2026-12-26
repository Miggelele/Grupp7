import json

""" 
    Uhhh, här är rätt mycket att förklara egentligen, en del av det tänker jag säger sig själv.
    Men lite Pyton lärdomar (finns en TLDR om du vill skippa detta) som kan vara intressanta.
    "with" är en "context manager" vilket basically ser till att filen stängs automatiskt när vi är färdiga med den. ÄVEN om något skulle gå fel.
    "W" Står för "write mode" vilket betyder att vi vill skriva till vår fil
"""
def writeData(data, filename):
    with open(filename, "w", encoding="utf-8") as file:
        pass