from abc import ABC, abstractmethod
from typing import Optional

import numpy as np

class AbstractCamera(ABC):

    @abstractmethod
    def connectCamera(self) -> None:
        """
        Connect the camera.
        """
        ...


    @abstractmethod
    def getImage(self) -> Optional[np.ndarray]:
        """
        Get one image from this camera.
        """
        ...
