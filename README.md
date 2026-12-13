# Line-Tracking Obstacle Detection Robot Car

MicroPython robot car that follows a black line and avoids obstacles automatically.

## What it does
- Follows a black line using 2x IR line sensors
- Stops automatically when an obstacle is detected within 20cm
- Reverses and turns to avoid the obstacle and find the line again
- Stops safely when the line is lost
- Shows live status in Thonny (Forward / Turn Left / Turn Right / Obstacle)

## How it works
The IR sensors constantly read the line — if both are on the line it goes straight, if one goes off the line it turns back toward the line. The HC-SR04 ultrasonic sensor constantly measures distance ahead. If an obstacle is closer than 20cm, the Pico stops the motors, reverses, turns around, and continues line tracking.

## Hardware Used
- Raspberry Pi Pico
- 2x IR Line Sensors
- HC-SR04 Ultrasonic Sensor
- L298N Motor Driver
- 2x DC Motors + Wheels
- Chassis + Battery Pack
- MicroPython

## Software Used
- Thonny IDE
- MicroPython

## How to run
1. Open `main.py` in Thonny
2. Connect the Raspberry Pi Pico via USB
3. Select MicroPython (Raspberry Pi Pico) as interpreter
4. Save the file as `main.py` on the Pico
5. Place the robot on a black line track
6. Power it on — it will start tracking the line automatically
