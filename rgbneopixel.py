import machine 
import time
import neopixel

PIN = 4
NUM_PIX = 3
np = neopixel.NeoPixel(machine.Pin(PIN), NUM_PIX)
np[0] = (225, 12, 0)  # Red
np.write()