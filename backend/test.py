from backend.ReaderWriter import writeData
from backend.APIHandler import trip

def testResRobot():
    startpoint = "Malmö hyllie"
    endPoint = "Lund bankgatan"

    testData = trip(startpoint, endPoint)

    print("Resultatet från resrobot är: ",testData)

    writeData(testData, "resRobotDummyData.json")

if __name__ == "__main__":
    testResRobot()