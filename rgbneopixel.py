import machine 
import time
import neopixel

PIN = 4
NUM_PIX = 3
np = neopixel.NeoPixel(machine.Pin(PIN), NUM_PIX)
np[0] = (135, 0, 55)  
np.write()
np[1] = (135, 55, 0)    
np.write()
np[2] = (115, 15, 115)      
np.write()