import RPi.GPIO as GPIO
from time import sleep
rpin = 11
gpin= 13
bpin = 15

GPIO.setmode(GPIO.BOARD)

GPIO.setup(rpin,GPIO.OUT)

GPIO.setup(gpin,GPIO.OUT)

GPIO.setup(bpin,GPIO.OUT)

ch = input("ENTER THE COLOUR (r,g,b) ")

if ch == 'r':
	GPIO.output(rpin,1)
	sleep(10)
	GPIO.output(rpin,0)
elif ch == 'g':
	GPIO.output(gpin,1)
	sleep(10)
	GPIO.output(gpin,0)
elif ch == 'b':
	GPIO.output(bpin,1)
	sleep(10)
	GPIO.output(bpin,0)
else:
	print("WRONG SELECTION (*_*)")

GPIO.cleanup()
