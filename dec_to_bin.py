import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BOARD)
GPIO.setup(7,GPIO.OUT)
GPIO.setup(11,GPIO.OUT)
GPIO.setup(13,GPIO.OUT)
GPIO.setup(15,GPIO.OUT)

choice = int(input("ENTER THE NUMBER YOU WANT TO PRINT: "))
'''
temp_choice = bin(choice)
b_choice = temp_choice[2:]
new_b_list = list(b_choice)
b_list = []
for i in new_b_list:
	b_list.append(int(i))
'''
b_num = format(choice,'04b')
b_list = []
for i in b_num:
	b_list.append(int(i))
print(b_list)
GPIO.output(7,b_list[0])
GPIO.output(11,b_list[1])
GPIO.output(13,b_list[2])	
GPIO.output(15,b_list[3])

time.sleep(5)

GPIO.output(7,0)
GPIO.output(11,0)
GPIO.output(13,0)
GPIO.output(15,0)

GPIO.cleanup()
