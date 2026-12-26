from backend.resRobot import getStopId, getTrips

"""Metoden ska anropas från frontend och frontend ska bara skicka vidare det användaren skrev in och vill söka på.
Metoden kör först getStopId för startpunkten i resan, sedan likadant för slutpunkten. Därefter när vi har
båda värdena så söker vi efter den faktiskta resan. Just nu retuneras det hela trip objektet men det
kan ändras på efterhand som vi ser vad frontend faktiskt vill ha tillbaks så att säga.
Author: Erik"""
API_KEY = ""
def trip(startPoint, endPoint):

    startPoint = getStopId(startPoint)
    endPoint = getStopId(endPoint)

    return getTrips(startPoint, endPoint)
