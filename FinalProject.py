from gpiozero import LED, Button, PWMOutputDevice
from time import sleep
from random import choice
from queue import Queue, Empty
5.
# -----------------------------
# SET UP LEDs
# -----------------------------

leds = {
    "green": LED(26),
    "red": LED(5),
    "yellow": LED(27),
    "blue": LED(22)
}

# -----------------------------
# SET UP BUTTONS
# -----------------------------

buttons = {
    "green": Button(18, pull_up=True, bounce_time=0.1),
    "red": Button(23, pull_up=True, bounce_time=0.1),
    "yellow": Button(6, pull_up=True, bounce_time=0.1),
    "blue": Button(13, pull_up=True, bounce_time=0.1)
}

# -----------------------------
# SET UP BUZZER
# -----------------------------

buzzer = PWMOutputDevice(16)

frequencies = {
    "green": 2500,
    "red": 2000,
    "yellow": 1000,
    "blue": 500
}

# -----------------------------
# GAME VARIABLES
# -----------------------------

sequence = []
score = 0
game_over = False

presses = Queue()

# -----------------------------
# BUTTON DETECTION
# -----------------------------

def button_pressed(color):
    presses.put(color)


# Connect each button to its color
for color in buttons:
    buttons[color].when_pressed = (
        lambda c=color: button_pressed(c)
    )

# -----------------------------
# TURN OFF ALL LEDs
# -----------------------------

def all_off():

    for led in leds.values():
        led.off()

    buzzer.off()

# -----------------------------
# PLAY ONE COLOR
# WATCH SEQUENCE
# -----------------------------

def play_color(color):

    leds[color].on()

    buzzer.frequency = frequencies[color]
    buzzer.value = 0.5

    sleep(1)

    leds[color].off()
    buzzer.off()

# -----------------------------
# PLAYER BUTTON FEEDBACK
# -----------------------------

def player_feedback(color):

    print("You pressed:", color.upper())

    # Turn on corresponding LED
    leds[color].on()

    # Play corresponding frequency
    buzzer.frequency = frequencies[color]
    buzzer.value = 0.5

    sleep(0.3)

    # Turn off LED and buzzer
    leds[color].off()
    buzzer.off()

# -----------------------------
# PLAY THE FULL SEQUENCE
# -----------------------------

def play_sequence():

    print("\nWatch the sequence!")

    # Clear old button presses
    while not presses.empty():
        presses.get_nowait()

    sleep(0.5)

    # Display each color in sequence
    for color in sequence:

        play_color(color)

        sleep(0.3)

    print("\nYour turn!")

    # Clear accidental presses during playback
    while not presses.empty():
        presses.get_nowait()

# -----------------------------
# CHECK PLAYER INPUT
# -----------------------------

def check_sequence():

    for expected_color in sequence:

        print("\nWaiting for your button...")

        try:

            # Wait 3 seconds for button press
            pressed = presses.get(timeout=3)

            # Display player's button and play sound
            player_feedback(pressed)

            # Check if button is correct
            if pressed != expected_color:

                print("\nWRONG BUTTON!")
                print("Expected:", expected_color.upper())
                print("You pressed:", pressed.upper())

                return False

        except Empty:

            print("\nTIME'S UP!")

            return False

    return True

# -----------------------------
# MAIN GAME
# -----------------------------

try:

    print("==============================")
    print("      MEMORY LED GAME")
    print("==============================")

    print("\nBUTTON FREQUENCIES:")
    print("Green  = 2500 Hz")
    print("Red    = 2000 Hz")
    print("Yellow = 1000 Hz")
    print("Blue   = 500 Hz")

    print("\nGet ready!")

    sleep(2)

    # Continue until player loses
    while not game_over:

        # Add a new random color
        new_color = choice(list(leds.keys()))

        sequence.append(new_color)

        print("\n------------------------------")
        print("ROUND:", len(sequence))
        print("SCORE:", score)
        print("------------------------------")

        # Play the complete sequence
        play_sequence()

        # Check player's response
        correct = check_sequence()

        if correct:

            # Award points
            score += 200

            print("\nCORRECT!")
            print("You earned 200 points!")
            print("Current score:", score)

            sleep(1)

        else:

            game_over = True

    # -----------------------------
    # GAME OVER
    # -----------------------------

    all_off()

    print("\n==============================")
    print("          GAME OVER")
    print("==============================")

    print("You reached round:", len(sequence))
    print("FINAL SCORE:", score)

    print("==============================")

except KeyboardInterrupt:

    print("\nGame stopped by user.")

finally:

    # Turn everything off
    all_off()

    # Clean up hardware
    buzzer.close()

    for led in leds.values():
        led.close()

    for button in buttons.values():
        button.close()