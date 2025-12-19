import RPi.GPIO as GPIO
from time import sleep

GPIO.setmode(GPIO.BOARD)
otp = 40
inp = 37
state = False
GPIO.setup(otp,GPIO.OUT)
GPIO.setup(inp,GPIO.IN,pull_up_down= GPIO.PUD_DOWN)
try:
	while True:
		readval = GPIO.input(inp)
		print(readval)
		sleep(0.5)
		if readval != False:
			state = not state
			GPIO.output(40,state)
		else:
			continue

except KeyboardInterrupt:
	GPIO.cleanup()
	print("\nTHE END")
