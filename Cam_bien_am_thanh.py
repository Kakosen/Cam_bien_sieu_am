from gpiozero import LED, DistanceSensor
import time 

sensor = DistanceSensor(echo = 14, trigger = 15)
led = LED(18)
while True:
	distance = sensor.distance * 100
	print("distance : ", distance)
	if distance < 50:
		led.on()
		sleep(1)
		led.off()
		sleep(1)
		led.on()
	else:
		led.off()
	time.sleep(0.5)
