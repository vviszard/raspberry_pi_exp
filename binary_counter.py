import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BOARD)
GPIO.setup(7,GPIO.OUT)
GPIO.setup(11,GPIO.OUT)
GPIO.setup(13,GPIO.OUT)
GPIO.setup(15,GPIO.OUT)

choice = int(input("ENTER THE NUMBER TILL YOU WANT TO COUNT: "))
for j in range(0,choice):

	b_num = format(j,'04b')
	b_list = []
	for i in b_num:
		b_list.append(int(i))
	print(b_list)
	GPIO.output(7,b_list[0])
	GPIO.output(11,b_list[1])
	GPIO.output(13,b_list[2])
	GPIO.output(15,b_list[3])
	time.sleep(1)

GPIO.cleanup()
