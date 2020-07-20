__author__ = "Heracles93"

import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np
plt.ion()

class OpencvCamera:

    def __init__(self, doTest : bool = False):
        """
        Init the camera and test it.

        Params:
            doTest : (bool) : test the camera if True (False by default)
        """
        self.camera = None
        print("Starting ...")
        self.connectCamera()
        print("Camera initiated ! Done")
        if doTest:
            plt.figure()
            plt.imshow(self.getImage(), origin="l")
            plt.title("Image test")


    def connectCamera(self, idx: int = 0):
        """
        Connect the opencv class to the camera at the specified index:

        Params:
            idx : (int) : index of the camera (0 by default)
        """
        self.camera = cv.VideoCapture(idx)

    def getImage(self):
        """
        Take a picture.
        """
        im_state, im = self.camera.read()
        if im_state:
            b, g, r = cv.split(im)
            im_rgb = cv.merge([r, g, b])
            return im_rgb[::-1,:]
        else:
            print("No camera connected ...")
            return False

if __name__ == "__main__":
    cam = OpencvCamera(doTest=True)
