from machine import Pin, PWM, time_pulse_us
from time import sleep, sleep_us

trig = Pin(3, Pin.OUT)
echo = Pin(2, Pin.IN)
red = Pin(15, Pin.OUT)
yellow = Pin(14, Pin.OUT)
green = Pin(13, Pin.OUT)
buzzer = PWM(Pin(17))
buzzer.freq(1500)
buzzer.duty_u16(0)

def distance():
    trig.value(0)
    sleep_us(2)
    trig.value(1)
    sleep_us(10)
    trig.value(0)
    t = time_pulse_us(echo, 1, 30000)
    if t < 0:
        return None
    return t / 58

def sound(on):
    buzzer.duty_u16(32768 if on else 0)

while True:
    d = distance()
    if d is None or d > 100:
        green.value(1); yellow.value(0); red.value(0)
        sound(False)
        sleep(0.2)
    else:
        print("Дистанція:", round(d), "см")
        green.value(d > 50)
        yellow.value(20 < d <= 50)
        red.value(d <= 20)
        sound(True)
        if d <= 10:
            sleep(0.1)
        else:
            sleep(0.05)
            sound(False)
            sleep(d / 150)