# Capture the box area as .png image to see if it's correct and adjust accordingly

from PIL import ImageGrab
import time

# change this as you test
# SCAN_REGION = (left, top, right, bottom)
SCAN_REGION = (545, 290, 550, 325)

print("Move to the game... capturing in 3 seconds")
time.sleep(3)

img = ImageGrab.grab(bbox=SCAN_REGION)
img.save("images/box_debug.png")

print("Saved as box_debug.png")