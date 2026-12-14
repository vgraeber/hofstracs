#include<stdio.h>
#include<bcm2835.h>
#include"MotorHat.h"

extern void initRobot() {
  initHat();
  left_trim = 0;
  right_trim = 0;
  run(RELEASE, 1);
  run(RELEASE, 2);
}

extern void left_speed(int speed) {
  speed += left_trim;
  setSpeed(speed, 1);
}

extern void right_speed(int speed) {
  speed += right_trim;
  setSpeed(speed, 2);
}

extern void stop() {
  run(RELEASE, 1);
  run(RELEASE, 2);
}

extern void forward(int speed) {
  left_speed(speed);
  right_speed(speed);
  run(FORWARD, 1);
  run(FORWARD, 2);
}

extern void backward(int speed) {
  left_speed(speed);
  right_speed(speed);
  run(BACKWARD, 1);
  run(BACKWARD, 2);
}

extern void right(int speed) {
  left_speed(speed);
  right_speed(speed);
  run(FORWARD, 1);
  run(BACKWARD, 2);
}

extern void left(int speed) {
  left_speed(speed);
  right_speed(speed);
  run(BACKWARD, 1);
  run(FORWARD, 2);
}