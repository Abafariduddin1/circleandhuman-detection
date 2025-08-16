import cv2
import numpy

google = cv2.imread("L.3/car.png")
car = cv2.imread("L.3/google.png")
greygooogle = cv2.cvtColor(google,cv2.COLOR_BGR2GRAY)
blurgoogle = cv2.blur(greygooogle,(5,5))
circledgoogle = cv2.HoughCircles(blurgoogle,cv2.HOUGH_GRADIENT,1,5,param1=50,param2=13,minRadius=5,maxRadius=30)
effects = numpy.int64(circledgoogle)
print(effects)
for i in effects[0]:
    cv2.circle(google,(i[0],i[1]),i[2],(255,255,255),10)
cv2.imshow("Screen",google)
cv2.waitKey(0)
cv2.waitkey(0)