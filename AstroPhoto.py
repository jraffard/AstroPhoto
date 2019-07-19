from fractions import Fraction      

class AstroPhoto():

    def __init__(self):
        self.focal = [16, 20, 24, 28, 36, 50, 85, 100, 135, 200, 300]
        self.focalUnit = "mm"
        self.apnSensor = ("Large Format", "APS-C")
        self.fieldsOfViewLargeFormat = [(74,97), (62,84), (53,74), (46,66), (37,53), (27,40), (16,24), (14,20), (10,15), (7,10), (4.5,7)]
        self.fieldsOfViewAPSC = [(50,71), (41,60), (35,51), (30,45), (24,35), (17,26), (10,15), (8.5,13), (6.5,10), (4.5,6.5), (3,4.5)]
        self.moonSize = 1/2
        self.canon200D = (4000, 6000)

    def getFieldAPN(self, apnSensorName: str, focalLength: int):
        """
            Return the field of view of your sensor in function of the focal.
            :param apnSensorName: (str) see apnSensor
            :param focalLenght: (int) see focal and focalUnit
            :return field: (tuple) with (y,x) in degrees
            Usage : 
                field = ap.getFieldAPN("APS-C", 100)
        """
        if apnSensorName == self.apnSensor[0]:
            return self.fieldsOfViewLargeFormat[self.focal.index(focalLength)]
        elif apnSensorName == self.apnSensor[1]:
            return self.fieldsOfViewAPSC[self.focal.index(focalLength)]
        else:
            return "Unknown APN"

    def calculateMoonSizeOnSensor(self, field: tuple, sensorSize: tuple = None):
        """
            Calculate the proportion of the moon on the sensor.
            :param field: (tuple)  field of view of the sensor (y,x)
            :param sensorSize: (tuple) sensor size in pixel (y,x).
                If sensorSize is None it take the sensor size of a canon EOS 200D
            Usage:
                ap.calculateMoonSizeOnSensor(field)
        """
        # Big side
        bigSide = 1 / field[1] * ap.moonSize
        print("The Moon occupies ", Fraction(bigSide).limit_denominator(1000)," (ie",round(bigSide*100, 2),"%) of the big side of the image.")
        # Small side
        smallSide = 1 / field[0] * ap.moonSize
        print("The Moon occupies ", Fraction(smallSide).limit_denominator(1000), " (ie ", round(smallSide*100, 2), "%) of the small side of the image.")
        if sensorSize:
            print("Which correspond to", int(sensorSize[1]*round(bigSide*100, 0)/100), "pixels of the image.")
        else:
            print("Which correspond to", int(self.canon200D[1]*round(bigSide*100, 0)/100), "pixels of the image.")
           


if __name__ == "__main__":
    ap = AstroPhoto()



#
