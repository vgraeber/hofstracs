#include<stdio.h>
#include<bcm2835.h>
#include"MotorHat.h"

#ifndef ROBOT
#define ROBOT

int left_trim, right_trim;

void initRobot();

void left_speed(int speed);

void right_speed(int speed);

void stop();

void forward(int speed);

void backward(int speed);

void right(int speed);

void left(int speed);

#endif