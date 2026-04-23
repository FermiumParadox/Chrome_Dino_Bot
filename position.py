# Use this file to find out the position of the screen on the screen where exactly you want to detect obstacles.

import pyautogui
import time

time.sleep(3)

for y in range(10):
    time.sleep(1)
    print(pyautogui.position())