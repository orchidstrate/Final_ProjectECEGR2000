from gpiozero import LED
from time import sleep

# Set up LEDs
green = LED(26)
red = LED(6)
yellow = LED(20)
white = LED(22)

print("Starting LED program!")

try:
    # Turn on all LEDs
    green.on()
    red.on()
    yellow.on()
    white.on()

    sleep(3)

    # Turn off all LEDs
    green.off()
    red.off()
    yellow.off()
    white.off()

    print("All LEDs turned off!")

except KeyboardInterrupt:
    print("Program stopped!")

finally:
    green.off()
    red.off()
    yellow.off()
    white.off()

