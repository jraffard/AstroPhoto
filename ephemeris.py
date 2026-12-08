from PIL import Image
import requests
from io import BytesIO
from matplotlib import pyplot as plt
import datetime
import numpy as np
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderServiceError

plt.ion()

class ParisLocation:
    def __init__(self):
        # Degrés décimaux
        self.latitude = 48.8534100
        self.longitude = 2.3488000 

class EphemerisAstroSurf:
    """
    Hourly data and sky views are established for an observation location with coordinates 47 ° North and 3 ° East. All times are expressed in Universal Time (UT). Add 1 hour during winter time and 2 hours during summer time (from March 29 to October 25 in 2020) to obtain the legal time in France.
    Wrapper of astrosurf.com page by Christian Sanchez 
    """

    def __init__(self, address: str = None):
        self.url = "http://www.astrosurf.com/ephem/images/index/"
        self.getCurrentDate()
        self.getCurrentLatLong(address=address)
        print(str(self.__class__) + " initialised !")

    def date2String(self, date: datetime.datetime) -> str:
        """
        Convert a datetime to string  YYYYMMDD

        Parameters:
            date: (datetime) : a date

        Return:
            strdate: (str) : date uin format YYYYMMDD
        """
        return date.strftime("%Y%m%d")


    def getCurrentDate(self, timeZone=None):
        """
        Get the current date framet datetime.

        Parameters:
            timeZone : the time zone if needed
        """
        self.current_date = datetime.datetime.now(timeZone)
        self.url_date = self.date2String(self.current_date)
        self.url_date_tomorrow = self.date2String(
            self.current_date + datetime.timedelta(days=1)
        )

    def getCurrentLatLong(
        self,
        address: str = None,
        user_agent: str = "AstroPhoto/1.0",
    ):
        if address is None:
            address = "5 Place Jules Janssen, 92190 Meudon" # Meudon Observatory
        geolocator = Nominatim(user_agent=user_agent)
        try:
            self.location = geolocator.geocode(address)
        except GeocoderServiceError:
            print("Geocoding service unavailable; location set to Paris.")
            self.location = ParisLocation()
        if self.location:
            print("Location set with:")
            print("\tLatitude: \t", self.location.latitude)
            print("\tLongitude: \t", self.location.longitude)
        else:
            raise ValueError("Unable to find the address: {!r}".format(address))

    def getImageFromWeb(self, url: str) -> Image.Image:
        """
        Wrapper to get an image from an url

        Parameters:
            url : (str) : the url of the image 

        Return:
            image : a decoded PIL image
        """
        with requests.get(url, timeout=15) as response:
            response.raise_for_status()
            with Image.open(BytesIO(response.content)) as image:
                return image.copy()

    def getImageFrowWeb(self, url: str) -> Image.Image:
        """Backward-compatible alias for :meth:`getImageFromWeb`."""
        return self.getImageFromWeb(url)

    def plotImage(self, image: Image.Image, title: str):
        """
        Wrapper to plot an image.

        Parameters:
            image: (np.array) : the image to plot
            title : (str) : the title of the image
        """
        plt.figure(title.replace(" ", ""))
        plt.imshow(image)
        plt.title(title)

    def getPlanetsVisibility(self, plot: bool = True):
        """
        The graph create summarizes the visibility of the planets for the night ranging from the date given in the lower left to the date given in the lower right (next day). The vertical lines of yellow indicate on the left the sunset on the right its rising; the vertical lines of green color materialize the duration of the dark night, period which begins at the end of the astronomical twilight (on the left) and ends at the beginning of the astronomical dawn (on the right).
        
        Parameters:
            plot: (bool) : plot if True
        """
        self.imv = self.getImageFromWeb(
            self.url + "visibilite/v" + self.url_date + ".png"
        )
        if plot:
            self.plotImage(self.imv, title="Planet Visibility")
    
    def getEphemerisOfTheNight(self, plot: bool = True):
        """
        The ephemeris of the night regroup the schedules of the phenomena taking place between noon of the day of the date and noon of the day after the date. When the Sun is up only the times (rising, passing to the meridian and setting) of the Moon are indicated.
        
        Parameters:
            plot: (bool) : plot if True
        """
        self.ime1 = self.getImageFromWeb(
            self.url + "ephemerides/e" + self.url_date + ".jpg"
        )
        self.imn = self.getImageFromWeb(
            self.url + "nuit/n" + self.url_date + ".jpg"
        )
        self.ime2 = self.getImageFromWeb(
            self.url + "ephemerides/e" + self.url_date_tomorrow + ".jpg"
        )
        if plot:
            self.plotImage(self.ime1, title="Ephemeris 1")
            self.plotImage(self.imn, title="Night")
            self.plotImage(self.ime2, title="Ephemeris 2")

    def getEphemerisSunrise(self, plot: bool = True):
        """        
        Parameters:
            plot: (bool) : plot if True
        """
        self.imc = self.getImageFromWeb(
            self.url + "couchant/C" + self.url_date + ".png"
        )
        if plot:
            self.plotImage(self.imc, title="Before Sunrise")

    def getVisibilityOfJupiterAndTheRedSpot(self, plot: bool = True):
        """
        Parameters:
            plot: (bool) : plot if True
        """
        self.imt = self.getImageFromWeb(
            self.url + "tacherouge/T" + self.url_date + ".png"
        )
        if plot:
            self.plotImage(self.imt, title="Visibility of Jupiter and the Red Spot")
            

if __name__ == "__main__":
    ep = EphemerisAstroSurf()