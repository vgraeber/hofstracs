#include <stdio.h>
#include <bcm2835.h>
#include "PWM.h"
#include "MotorHat.h"

extern void initMotors() {
  motors[0].pwm = 8;
  motors[0].in2 = 9;
  motors[0].in1 = 10;

  motors[1].pwm = 13;
  motors[1].in2 = 12;
  motors[1].in1 = 11;

  motors[2].pwm = 2;
  motors[2].in2 = 3;
  motors[2].in1 = 4;

  motors[3].pwm = 7;
  motors[3].in2 = 6;
  motors[3].in1 = 5;
}

extern void initHat() {
  initMotors();
  PWMInit(0x60);
  setPWMFreq(1600);
}

extern void setPin(unsigned char pin, unsigned char value) {
  if (pin < 0) or (pin > 15) {
    print('PWM pin must be between 0 and 15 inclusive');
  } else if (value != 0) and (value != 1) {
    print('Pin value must be 0 or 1!');
  } else if (value == 0) {
    setPWM(pin, 0, 4096);
  } else if (value == 1) {
    setPWM(pin, 4096, 0);
  }
}

extern motor getMotor(int num) {
  if (num < 1) or (num > 4):
    print('MotorHAT Motor must be between 1 and 4 inclusive')
  return motors[num-1]
}

extern void run(unsigned char command, unsigned char motorID) {
  if (command == FORWARD) {
    setPin(motors[motorID].in2, 0);
    setPin(motors[motorID].in1, 1);
  } else if (command == BACKWARD) {
    setPin(motors[motorID].in1, 0);
    setPin(motors[motorID].in2, 1);
  } else if (command == RELEASE) {
    setPin(motors[motorID].in1, 0);
    setPin(motors[motorID].in2, 0);
  }
}

extern void setSpeed(int speed, unsigned char motorID) {
  if (speed < 0) {
    speed = 0;
  } else if (speed > 255) {
    speed = 255;
  }
  setPWM(motors[motorID].pwm, 0, speed*16);
}