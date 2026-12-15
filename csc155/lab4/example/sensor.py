import RPi.GPIO as GPIO

import time


GPIO.setmode(GPIO.BCM)

TRIG = 23
ECHO = 24

print "Distance Measurement In Progress"

GPIO.setup(TRIG,GPIO.OUT)

GPIO.setup(ECHO, GPIO.IN)

GPIO.output(TRIG,False)

print "Waiting For Sensor To Settle"

time.sleep(2)
print "Set TRIG to true"

GPIO.output(TRIG,True)

print "Sleep"

time.sleep(0.00001)

print "Set TRIG to False"
GPIO.output(TRIG,False)

print "First While Loop"
while GPIO.input(ECHO)==0:
    pulse_start = time.time()

print "pulse_start : ", pulse_start;

print "Second while loop"
while GPIO.input(ECHO)==1:
    pulse_end = time.time()

pulse_duration = pulse_end - pulse_start

print "pulse_duration : ", pulse_duration

distance = pulse_duration * 17150

distance = round(distance,2)

print "Distance:", distance, "cm"

GPIO.cleanup()

