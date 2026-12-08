__author__ = "Heracles93"

from fractions import Fraction

class APN:
    """ APN Class wrapper """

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
        if height <= 0 or width <= 0:
            raise ValueError("Sensor dimensions must be positive.")
        if pixelSize <= 0:
            raise ValueError("Pixel size must be positive.")
        self.name = name
        self.sensorType = sensorType
        self.pixelSize = pixelSize
        self.size = (height, width)
        print("apn '" + self.name + "' with " + str(height*width/10**6) +" MPx created")

class Telescope:

    def __init__(self, diam: int = 150, focal: int = 1800):
        if diam <= 0 or focal <= 0:
            raise ValueError("Telescope diameter and focal length must be positive.")
        self.diam = diam
        self.focal = focal
        self._humanFocal = 6 # focal of human pupil in mm
        self._humanMinimumPupil = 0.4
        self.getGMin()
        self.getGMax()


    def getGMin(self):
        """
        Calculate the minimum magnification of the telescope  that will exploit the entire surface of a human pupil
        """
        self.gMin = self.diam / self._humanFocal
        return self.gMin

    def getGMax(self):
        """
        Calculate the maximum magnification of the telescope
        """
        self.gMax = self.diam / self._humanMinimumPupil
        return self.gMax

class AstroPhoto:
    """ AstroPhoto Main Class """

    def __init__(self, camera: APN):
        """
        """
        self.camera = camera
        self._focal = [16, 20, 24, 28, 36, 50, 85, 100, 135, 200, 300]
        self._focalUnit = "mm"
        self._apnSensor = ("Large Format", "APS-C")
        self._fieldsOfViewLargeFormat = [(74,97), (62,84), (53,74), (46,66), (37,53), (27,40), (16,24), (14,20), (10,15), (7,10), (4.5,7)] # from "Les secrets de l'Astrophoto" de Thieery Legault
        self._fieldsOfViewAPSC = [(50,71), (41,60), (35,51), (30,45), (24,35), (17,26), (10,15), (8.5,13), (6.5,10), (4.5,6.5), (3,4.5)] # from "Les secrets de l'Astrophoto" de Thieery Legault
        self._moonSize = 1/2
        print("ap initialised!")

    def getFieldAPN(self, focalLength: int = 100):
        """
            Return the field of view of your sensor in function of the focal.
            :param focalLenght: (int) see focal in mm as 'self._focalUnit'
            :return field: (tuple) with (y,x) in degrees
            Usage : 
                field = ap.getFieldAPN(100)
        """
        try:
            focal_index = self._focal.index(focalLength)
        except ValueError as exc:
            raise ValueError(
                "Unsupported focal length. Choose one of: {}".format(self._focal)
            ) from exc

        if self.camera.sensorType == self._apnSensor[0]:
            return self._fieldsOfViewLargeFormat[focal_index]
        if self.camera.sensorType == self._apnSensor[1]:
            return self._fieldsOfViewAPSC[focal_index]
        raise ValueError(
            "Unsupported sensor type {!r}. Choose one of: {}".format(
                self.camera.sensorType, self._apnSensor
            )
        )

    def getMoonSizeOnSensor(self, focalLength: int = 100):
        """
            Calculate the proportion of the moon on the sensor.
                If sensorSize is None it take the sensor size of a Canon EOS 200D

            :param focalLenght: (int) see focal in mm as 'self._focalUnit'

            Usage:
                ap.calculateMoonSizeOnSensor(field)
        """
        field = self.getFieldAPN(focalLength)
        # The field values are (vertical, horizontal), in degrees.
        bigSide = 1 / field[1] * self._moonSize
        smallSide = 1 / field[0] * self._moonSize
        print("The Moon should take", Fraction(bigSide).limit_denominator(1000),
              "(ie", round(bigSide * 100, 2), "%) of the big side of the image.")
        print("The Moon should take", Fraction(smallSide).limit_denominator(1000),
              "(ie", round(smallSide * 100, 2), "%) of the small side of the image.")
        image_width = self.camera.size[1] if self.camera.size is not None else 6000
        nbPixel = round(image_width * bigSide)
        print("Which corresponds to", nbPixel, "pixels of the image.")
        return bigSide*100, smallSide*100, nbPixel

    def getPixelScale(self, focalLength: int = 100, unit: str = "degrees"):
        """
             :param focalLenght: (int) see focal in mm as 'self._focalUnit'

        """
        field = self.getFieldAPN(focalLength)
        if self.camera.size is None or self.camera.size[1] <= 0:
            raise ValueError("A valid camera sensor width is required.")
        degrees = field[1]/self.camera.size[1]
        if unit == "degrees":
            return degrees
        elif unit == "arcsec":
            return degrees * 3600
        raise ValueError("Unsupported unit {!r}. Choose 'degrees' or 'arcsec'.".format(unit))

    def getFrame(self):
        raise NotImplementedError(
            "Frame capture is not implemented; use a camera backend directly."
        )


if __name__ == "__main__":
    ap = AstroPhoto(camera=APN("canon200D", "APS-C", 4000, 6000, 3.75))
