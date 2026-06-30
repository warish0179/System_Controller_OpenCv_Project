# System_Controller_OpenCv_Project

# AI Gesture Laptop Controller 🚀

An advanced computer vision project that allows you to fully control your laptop's system cursor, clicks, and menus using hand gestures. Powered by **OpenCV**, **MediaPipe**, and **PyAutoGUI**. 

This system features a **Floating Camera Preview Window** that stays on top of all application windows, along with **Advanced Interpolation** to ensure your cursor can easily reach the absolute corners of your screen (to Close, Minimize, or Maximize windows).

---

## ✨ Features

* ✊ **Fist-Controlled Tracking (Muthi):** Clench your hand into a fist to smoothly glide the mouse cursor across your desktop.
* 👌 **Natural Clicks:** Simple pinch gestures for Left and Right clicks.
* 📐 **Edge-to-Edge Reach:** Built-in boundary padding ensures you can reach application close ($X$) buttons instantly.
* 📌 **Picture-in-Picture Stream:** The camera preview window stays pinned on top of web browsers, text editors, and apps.
* 🛡️ **Safety Failsafe:** Instantly stop the script by dragging your physical mouse to any corner of your monitor.

---

## 🛠️ Tech Stack & Dependencies

* **Python 3.x**
* **OpenCV** (Visual capture and frame rendering)
* **MediaPipe** (Lightweight, low-latency hand skeleton tracking)
* **PyAutoGUI** (OS-level mouse emulation)
* **NumPy** (Coordinate interpolation math)
* **Screeninfo** (Detects native monitor resolutions dynamically)

---

## 🚀 Getting Started

### 1. Installation
Clone or navigate to your project directory and install the required dependencies using pip:

```bash
pip install opencv-python mediapipe pyautogui screeninfo numpy

### 2. Running the Application
Execute the main script from your terminal:

```bash
python system_controller.py

🎮 How to Control Your System

Gesture                     Action            Description

Closed Fist (Muthi)        	Move Mouse       	Clench all 4 fingers down. Move your fist to move the pointer.
Open Hand	                  Idle Mode       	Disengages cursor movement so you can park your mouse in place.
Index + Thumb Pinch	        Left Click       	Touch your index finger and thumb together. Perfect for closing apps.
Middle + Thumb Pinch	      Right Click	      Touch your middle finger and thumb together to open context menus.

💡 Tip: Look for the Blue Bounding Box in the camera preview window. Moving your fist to the edge of this blue inner box forces the cursor to reach the absolute edge of your laptop monitor.

🛑 How to Exit

Normal Exit: Click on the floating camera window and press the q key on your keyboard.
Emergency Failsafe: If the cursor behaves unexpectedly, forcefully push your physical mouse/trackpad cursor into any of the four absolute corners of your screen. This will trigger PyAutoGUI's built-in fail-safe and abort the script immediately.
