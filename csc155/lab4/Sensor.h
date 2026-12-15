#include<bcm2835.h>
#include<stdio.h>
#include<stdlib.h>
#include<time.h>
#include<sys/time.h>

#ifndef SENSOR
#define SENSOR

double get_time();

void gpio_reset();

#endif