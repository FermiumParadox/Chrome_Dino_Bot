# 🦖 Chrome Dino Game Bot

An automated Python bot that plays the Chrome Dino game using screen capture and pixel detection — no machine learning required.

---

## 📸 Preview

![Preview](images/preview_1.png)
![Preview](images/preview_2.png)

---

## 🚀 Features

* Real-time obstacle detection using screen capture
* Works in both **day and night mode**
* Dynamic jump timing based on game speed
* Lightweight and fast execution

---

## 🛠️ Tech Stack

* Python
* Pillow (image processing)
* PyAutoGUI (keyboard automation)

---

## 📂 Project Structure

```
day-94-automate-the-google-dinosaur-game/
│── images/
│   ├── box_debug.png
│   ├── preview_1.png
│   ├── preview_2.png
│
│── capture_box.py
│── dino_bot.py
│── position.py
│── requirements.txt
│── README.md
│── .gitignore
```

---

## ⚙️ How It Works

The bot scans a small region in front of the dinosaur and checks pixel values:

* **Day mode** → detects dark pixels (cactus)
* **Night mode** → detects light pixels

It dynamically adjusts how early it jumps based on how fast the game is getting.

Core logic:

```python
if (not is_night and pixel_val < 140) or (is_night and pixel_val > 115):
```

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Open the game

Go to:

```
chrome://dino
```

### 3. Run the bot

```
python dino_bot.py
```

⚠️ You’ll have ~3 seconds to switch to the game window.

---

## 🧪 Debug Tools

* `capture_box.py` → Capture detection area
* `position.py` → Find screen coordinates

---


## 💡 Future Improvements

* Ducking for flying obstacles (birds)
* OpenCV-based detection
* Reinforcement learning version

---

## 📌 Notes

* Works best on consistent screen resolution
* You may need to tweak `SCAN_REGION` for your setup

---

Built as a hands-on project to explore automation and basic computer vision.
