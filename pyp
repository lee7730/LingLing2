import cv2
import numpy as np
import pyautogui
from cv2 import *
from PIL import Image

def screenshot():
    screenshot = pyautogui.screenshot() 
    image1 = np.array(screenshot)   
    image1 = pyautogui.screenshot("image1.png")
    img = Image.open("image1.png")
    img.show()
    # img.wait()
    return image1
    
def camera():
    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()
    if ret:
        print("Image captured successfully.")
        cv2.imshow("Captured", frame)         
        cv2.imwrite("captured_image.png", frame)  
        cv2.waitKey(0)                      
        cv2.destroyWindow("Captured")       
    else:
        print("Failed to capture image.")
    cam.release()

print("screenshot or camera")
input = input("Enter s for screenshot or c for camera: ")
if input == "s":
#screenshotshit
    screenshot()

elif input == "c":

#camerashit
    camera()