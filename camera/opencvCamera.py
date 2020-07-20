__author__ = "Heracles93"

from abstract import AbstractCamera

import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np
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
            plt.figure()
            plt.imshow(self.getImage(), origin="l")
            plt.title("Image test")
        print("Camera initiated ! Done")


    def connectCamera(self, idx: int = 0):
        """
        Connect the opencv class to the camera at the specified index:

        Params:
            idx : (int) : index of the camera (0 by default)
        """
        self._idx = idx
        self.camera = cv.VideoCapture(self._idx)

    def getImage(self):
        """
        Take a picture.
        """
        im_state, im = self.camera.read()
        if im_state:
            # b, g, r = cv.split(im)
            # im_rgb = cv.merge([r, g, b])
            im_rgb = cv.cvtColor(im, cv.COLOR_BGR2RGB)
            return im_rgb[::-1,:]
        else:
            print("No camera connected ...")
            return False

    def getStatus(self):
        """Get the status of the camera
        """
        return self.camera.isOpened()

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
        if state is True:
            self.camera.open(self._idx)
        elif state is False:
            self.camera.release()

# cv.imwrite("test.png", cam.getImage()) # to write as jpg

if __name__ == "__main__":
    cam = OpencvCamera(doTest=True)
