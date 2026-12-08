__author__ = "Heracles93"

from .abstract import AbstractCamera

import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np
from typing import Optional
plt.ion()

class OpencvCamera(AbstractCamera):

    def __init__(self, doTest : bool = False):
        """
        Init the camera and test it.

        Params:
            doTest : (bool) : test the camera if True (False by default)
        """
        self.camera = None
        print("Starting ...")
        self.connectCamera()
        if doTest:
            image = self.getImage()
            if image is None:
                raise RuntimeError("The camera did not return an image.")
            plt.figure()
            plt.imshow(image, origin="lower")
            plt.title("Image test")
        print("Camera initiated ! Done")


    def connectCamera(self, idx: int = 0):
        """
        Connect the opencv class to the camera at the specified index:

        Params:
            idx : (int) : index of the camera (0 by default)
        """
        if self.camera is not None:
            self.camera.release()
        self._idx = idx
        self.camera = cv.VideoCapture(self._idx)
        if not self.camera.isOpened():
            self.camera.release()
            self.camera = None
            raise RuntimeError("Unable to open camera at index {}.".format(idx))

    def getImage(self) -> Optional[np.ndarray]:
        """
        Take a picture.
        """
        if self.camera is None or not self.camera.isOpened():
            raise RuntimeError("The camera is not connected.")
        im_state, im = self.camera.read()
        if im_state:
            im_rgb = cv.cvtColor(im, cv.COLOR_BGR2RGB)
            return im_rgb[::-1,:]
        return None

    def getStatus(self):
        """Get the status of the camera
        """
        return self.camera is not None and self.camera.isOpened()

    def getCameraIdx(self):
        """Get the index of the camera
        """
        return self._idx

    def setPower(self, state : bool):
        """
        This command is used to control the power of the cameraself.

        Params:
            state : (bool) : True to set on and false to set off
        """
        if state:
            if self.camera is None:
                self.connectCamera(self._idx)
            elif not self.camera.isOpened() and not self.camera.open(self._idx):
                raise RuntimeError("Unable to reopen camera at index {}.".format(self._idx))
        else:
            if self.camera is None:
                return
            self.camera.release()

# cv.imwrite("test.png", cam.getImage()) # to write as jpg

if __name__ == "__main__":
    cam = OpencvCamera(doTest=True)
