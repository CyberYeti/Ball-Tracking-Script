import cv2 as cv
import numpy as np

capture = cv.VideoCapture(1) #This gets the webcam

while True:
    #Get Frame
    ret, frame = capture.read()
    width = int(capture.get(3))
    height = int(capture.get(4))

    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)
    
    #Thresholding Blue color
    #This is the thresholding range of colors in HSV
    lowerBlue = np.array([90,50,50])
    higherBlue = np.array([140,255,255])
    blueMask = cv.inRange(hsv,lowerBlue,higherBlue)
    blueLayer = cv.bitwise_and(frame, frame, mask = blueMask)

    cv.imshow("Blue Thresholding", blueLayer)
    

    if cv.waitKey(20) == ord('q'):
        break

capture.release()
cv.destroyAllWindows()