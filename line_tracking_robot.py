# Line-Tracking & Obstacle-Detection Robot Car
# Rebuilt version of 2nd-year project - MicroPython on Raspberry Pi Pico
# Thonny IDE

from machine import Pin, PWM, time_pulse_us
import time

# --- IR Line Sensors ---
# 0 = on black line, 1 = off line (depending on your sensor)
left_sensor = Pin(16, Pin.IN)
right_sensor = Pin(17, Pin.IN)

# --- Ultrasonic Sensor HC-SR04 ---
trig = Pin(18, Pin.OUT)
echo = Pin(19, Pin.IN)

# --- Motors via L298N ---
# Left motor
left_forward = PWM(Pin(2))
left_back = PWM(Pin(3))
# Right motor
right_forward = PWM(Pin(4))
right_back = PWM(Pin(5))

for motor in [left_forward, left_back, right_forward, right_back]:
    motor.freq(1000)

def stop():
    for motor in [left_forward, left_back, right_forward, right_back]:
        motor.duty_u16(0)

def forward(speed=30000):
    left_forward.duty_u16(speed)
    left_back.duty_u16(0)
    right_forward.duty_u16(speed)
    right_back.duty_u16(0)

def turn_left(speed=25000):
    left_forward.duty_u16(0)
    left_back.duty_u16(0)
    right_forward.duty_u16(speed)
    right_back.duty_u16(0)

def turn_right(speed=25000):
    left_forward.duty_u16(speed)
    left_back.duty_u16(0)
    right_forward.duty_u16(0)
    right_back.duty_u16(0)

def turn_around():
    # Reverse then turn right to avoid obstacle
    left_back.duty_u16(25000)
    right_back.duty_u16(25000)
    time.sleep(0.5)
    turn_right()
    time.sleep(0.7)

def get_distance():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)
    if duration <= 0:
        return 999
    # Speed of sound: 34300 cm/s / 2
    distance = (duration * 0.0343) / 2
    return distance

# --- Main Loop ---
print("Robot started - Line Tracking + Obstacle Detection")

while True:
    distance = get_distance()
    left = left_sensor.value()
    right = right_sensor.value()

    # 1. OBSTACLE DETECTION - Stop if obstacle < 20cm
    if distance < 20:
        print(f"Obstacle! Distance: {distance:.1f} cm - Stopping")
        stop()
        time.sleep(0.5)
        turn_around()
        continue

    # 2. LINE TRACKING
    if left == 0 and right == 0:
        # Both on line - go straight
        forward()
        print("On line - Forward")

    elif left == 1 and right == 0:
        # Left off line - turn right to get back
        turn_right()
        print("Left off - Turn Right")

    elif left == 0 and right == 1:
        # Right off line - turn left to get back
        turn_left()
        print("Left off - Turn Left")

    else:
        # Both off line - lost line, stop
        stop()
        print("Line lost - Stopped")

    time.sleep(0.05)
