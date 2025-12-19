import RPi.GPIO as pin
import time as t

pin.setmode(pin.BOARD)

pin.setup(11,pin.OUT)
n = int(input("Please Enter the Number of times you want to blink the LEDs: "))
for i in range (0,n):
	pin.output(11,1)
	t.sleep(0.5)
	pin.output(11,0)
	t.sleep(0.5)
pin.cleanup()
