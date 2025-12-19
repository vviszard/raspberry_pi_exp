import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BOARD)
inpin = 37
GPIO.setup(inpin,GPIO.IN,pull_up_down = GPIO.PUD_DOWN)
from time import sleep

try: 
	while 1:
		read_value = GPIO.input(inpin)
		print(read_value)
		sleep(0.5)
except KeyboardInterrupt:
	GPIO.cleanup()
