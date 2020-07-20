from abc import ABC, abstractmethod, abstractclassmethod

import numpy as np

class AbstractCamera(ABC):

    @abstractmethod
    def connectCamera(self):
        """
        Connect the camera.
        """
        ...


    @abstractmethod
    def getImage(self) -> np.array:
        """
        Get one image from this camera.
        """
        ...
