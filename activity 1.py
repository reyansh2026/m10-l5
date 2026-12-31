import cv2
import numpy as np
def colortint(image, filtertype):
    filteredimage=image.copy()
    if filtertype=="red_tint":
        filteredimage[:,:,1]=0
        filteredimage[:,:,0]=0
    elif filtertype=="green_tint":
        filteredimage[:,:,0]=0
        filteredimage[:,:,2]=0
    elif filtertype=="blue_tint":
        filteredimage[:,:,1]=0
        filteredimage[:,:,2]=0
    elif filtertype=="increase_red":
        filteredimage[:,:,2]=cv2.add(filteredimage[:,:,2], 50)
    elif filtertype=="decrease_blue":
        filteredimage[:,:,0]=cv2.subtract(filteredimage[:,:,0], 50)
    return filteredimage
path='road.jpg'
image=cv2.imread(path)
if image is None:
    print("Error! Image not found")
else:
    filtertype="Original"
    print("Choose from the following:\n (r) Red Tint\n (b) Blue Tint\n (g) Green Tint\n (i) Increase Red\n (d) Decrease Blue\n (q) Quit\nEnter Here: ")
    while True:
        filteredimage=colortint(image, filtertype)
        cv2.imshow("filtered image", filteredimage)
        key=cv2.waitKey(0) & 0xFF
        if key==ord("r"):
            filtertype="red_tint"
        if key==ord("b"):
            filtertype="blue_tint"
        if key==ord("g"):
            filtertype="green_tint"
        if key==ord("i"):
            filtertype="increase_red"
        if key==ord("d"):
            filtertype="decrease_blue"
        if key==ord("q"):
            break
cv2.destroyAllWindows