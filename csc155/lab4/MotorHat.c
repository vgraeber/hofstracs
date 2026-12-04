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
  PWMInit(0x60);
  setPWMFreq(1600);
}

extern void run(unsigned char command, unsigned char motorID) {
  if (command == FORWARD) {
    motors[motorID].pwm = setPin(IN2pin, 0);
    motors[motorID].pwm = setPin(IN1pin, 1);
  } else if (command == BACKWARD) {
    motors[motorID].pwm = setPin(IN1pin, 0);
    motors[motorID].pwm = setPin(IN2pin, 1);
  } else if (command == RELEASE) {
    motors[motorID].pwm = setPin(IN1pin, 0);
    motors[motorID].pwm = setPin(IN2pin, 0);
  }
}

extern void setPin(unsigned char pin, unsigned char value) {
  if (pin < 0) or (pin > 15) {
      raise NameError('PWM pin must be between 0 and 15 inclusive');
  } else if (value != 0) and (value != 1) {
      raise NameError('Pin value must be 0 or 1!');
  } else if (value == 0) {
      setPWM(pin, 0, 4096);
  } else if (value == 1) {
      setPWM(pin, 4096, 0);
  }
}