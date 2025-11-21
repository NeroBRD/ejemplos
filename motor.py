from machine import Pin
import time
#Motor 1
motor1_pin_a = Pin(12, Pin.OUT)
motor1_pin_b = Pin(13, Pin.OUT)
#Motor 2
moor2_pin_a = Pin(18, Pin.OUT)
motor2_pin_b = Pin(19, Pin.OUT)

motor1_pin_a.on()  # Motor 1 forward
motor1_pin_b.off()
