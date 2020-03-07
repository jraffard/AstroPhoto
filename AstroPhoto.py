from fractions import Fraction      

class APN():
    """
    APN Class wrapper
    """

    def __init__(self, name: str, sensorType: str, height: int, width: int, pixelSize: float):
        """
        Initialize the APN parameters.

        Parameters:
            name : (str) : name of the APN
            sensorType : (str) : type of the APN
            height : (int) : height of the sensor in pixel
            width : (int) : width of the sensor in pixel
            pixelSize : (float) : size of a pixel of the sensor in micron
        """
        self.name = name
        self.sensorType = sensorType
        self.pixelSize = pixelSize
        self.size = (height, width)

class AstroPhoto():

    def __init__(self, camera: APN):
        """
        """
        self.camera = camera
        print("apn '" + camera.name + "' created")
        self._focal = [16, 20, 24, 28, 36, 50, 85, 100, 135, 200, 300]
        self._focalUnit = "mm"
        self._apnSensor = ("Large Format", "APS-C")
        self._fieldsOfViewLargeFormat = [(74,97), (62,84), (53,74), (46,66), (37,53), (27,40), (16,24), (14,20), (10,15), (7,10), (4.5,7)]
        self._fieldsOfViewAPSC = [(50,71), (41,60), (35,51), (30,45), (24,35), (17,26), (10,15), (8.5,13), (6.5,10), (4.5,6.5), (3,4.5)]
        self.moonSize = 1/2

    def getFieldAPN(self, focalLength: int = 100):
        """
            Return the field of view of your sensor in function of the focal.
            :param focalLenght: (int) see focal in mm as 'self._focalUnit'
            :return field: (tuple) with (y,x) in degrees
            Usage : 
                field = ap.getFieldAPN("APS-C", 100)
        """
        if self.camera.sensorType == self._apnSensor[0]:
            return self._fieldsOfViewLargeFormat[self._focal.index(focalLength)]
        elif self.camera.sensorType == self._apnSensor[1]:
            return self._fieldsOfViewAPSC[self._focal.index(focalLength)]
        else:
            return "Unknown APN"

    def getMoonSizeOnSensor(self, field: tuple, sensorSize: tuple = None):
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
            nbPixel = int(sensorSize[1]*round(bigSide*100, 0)/100)
            print("Which correspond to", nbPixel, "pixels of the image.")
        else:
            nbPixel = int(self.camera.size[1]*round(bigSide*100, 0)/100)
            print("Which correspond to", nbPixel, "pixels of the image.")
        return bigSide*100, smallSide*100, nbPixel

    def getPixelScale(self, field: tuple, sensorSize: tuple = None, unit: str = "degrees"):
        """
        """
        if sensorSize == None:
            sensorSize = self.camera.size
        degrees = field[1]/sensorSize[1]
        if unit == "degrees":
            return degrees
        elif unit == "arcsec":
            arcsec = int(round(degrees*3600, 0))
            return arcsec

    def getdata(self):
        pass


           


if __name__ == "__main__":
    ap = AstroPhoto(camera=APN("canon200D", "APS-C", 4000, 6000, 3.75))
    print("ap initialised!")
