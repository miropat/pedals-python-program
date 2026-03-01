This project allows old analog racing pedals (originally designed to connect directly to a steering wheel base) to be used as a standalone USB controller on Windows — even with a non-HID Arduino like the Arduino Uno.

Instead of using a HID-capable board, the Arduino reads pedal values and sends them over serial to a PC. A Python script then converts those values into a virtual joystick using vJoy, making the pedals appear as a standard game controller to Windows and games like Assetto Corsa.

🔧 How It Works

Arduino Uno

Reads throttle and brake values using analogRead()

Sends comma-separated values over USB serial (e.g. 512,120)

Python Script (pedals.py)

Reads serial data from Arduino

Applies:

Deadzones (low-end noise filtering)

High-end calibration (ensures full pedal press registers 100%)

Optional smoothing

Sends scaled values to a virtual joystick using pyvjoy

vJoy Driver (Windows)

Creates a virtual joystick device

Receives axis updates from Python

Makes pedals visible in joy.cpl and in games

🧠 Why This Project Exists

Older pedal sets often:

Require proprietary wheelbases

Use simple potentiometers internally

Cannot function as standalone USB devices

This project demonstrates that:

You don’t need a HID-capable microcontroller

Serial communication + software bridging is enough

Old hardware can be repurposed instead of discarded

It’s a practical example of combining:

Embedded programming (Arduino)

PC-side scripting (Python + pyvjoy)

Virtual device drivers (vJoy)

⚙️ Features

Works with Arduino Uno (no native USB HID support required)

Adjustable low and high deadzones

Full 0–100% pedal scaling

Optional smoothing to eliminate flicker

Compatible with Windows games supporting joystick input

🖥️ Requirements

Arduino Uno (or similar non-HID board)

Python 3

pyserial

pyvjoy

vJoy driver (Windows)

🎮 Use Case

Originally built to:

Reuse old Nitro racing pedals

Integrate them into a custom DIY force feedback wheel

Use them in Assetto Corsa
