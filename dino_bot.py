import pyautogui
from PIL import ImageGrab
import time

SCAN_REGION = (560, 290, 820, 325)
# Base distance for the start of the game
BASE_TRIGGER_DISTANCE = 10
# Maximum look-ahead so it doesn't jump at things too far away
MAX_TRIGGER = 160

# Track when the game started to calculate speed increase
start_time = time.time()


def detect_obstacle():
    # 1. Calculate the new trigger distance based on time elapsed
    elapsed = time.time() - start_time
    # As time goes up, the look-ahead distance increases
    current_trigger = min(BASE_TRIGGER_DISTANCE + (elapsed * 2.6), MAX_TRIGGER)

    image = ImageGrab.grab(bbox=SCAN_REGION)
    gray = image.convert('L')

    # --- NIGHT MODE DETECTION ---
    # Check a pixel at the top-left (0,0). If it's dark (<127), it's night mode.
    is_night = gray.getpixel((0, 0)) < 127

    width, height = gray.size
    pixels = gray.getdata()

    closest_x = None

    for x in range(width):
        for y in range(height):
            pixel_val = pixels[y * width + x]

            # --- MODIFIED LOGIC FOR NIGHT MODE ---
            # Day: Look for dark (<140). Night: Look for light (>115).
            if (not is_night and pixel_val < 140) or (is_night and pixel_val > 115):
                closest_x = x
                break
        if closest_x is not None:
            break

    # 2. Use the dynamic current_trigger instead of a fixed 65
    return closest_x is not None and closest_x < current_trigger


def jump():
    pyautogui.press("space")


time.sleep(3)
pyautogui.press("space")

while True:
    if detect_obstacle():
        jump()
        # 3. Add a tiny cooldown so it doesn't double-jump on the same cactus
        time.sleep(0.01)
    # Remove the sleep 0.001 to make it as fast as possible
