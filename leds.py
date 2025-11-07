from machine import Pin
import time
led = Pin(12, Pin.OUT)
led2 = Pin(13, Pin.OUT)
led3 = Pin(18, Pin.OUT)
led4 = Pin(19, Pin.OUT)

led.on() #Encender led
led2.on()
led3.on()
led4.on()
set delay(1000)
