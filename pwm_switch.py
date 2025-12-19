from time import sleep
import RPi.GPIO as gp
gp.setmode(gp.BOARD)
gp.setup(40,gp.OUT)

gp.setup(11,gp.IN,pull_up_down = gp.PUD_DOWN)
gp.setup(12,gp.IN,pull_up_down = gp.PUD_DOWN)
pwm = gp.PWM(40,100)

dtcl = 0
pwm.start(dtcl)

try:
	while True:

		readval1 = gp.input(11)
		readval2 = gp.input(12)
		sleep(0.25)
		if readval1 == 1:
			if dtcl<100:
				dtcl += 20 
				pwm.ChangeDutyCycle(dtcl)
				print("+")
			else:
				print("YOU CAN NOT GO UP ANYMORE!")
				continue

		if readval2 == 1:
			if dtcl>0:
				dtcl -= 20
				pwm.ChangeDutyCycle(dtcl)
				print("-")
			else:
				print("YOU CAN NOT GO DOWN ANYMORE!")
				continue
except KeyboardInterrupt:
	pwm.stop()
	gp.cleanup()
	print("NICEEE!")

