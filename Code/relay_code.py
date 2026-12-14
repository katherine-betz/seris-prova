
"""
Relay control for the two-Omron-relay PROVA 210 system.

Hardware:
- Raspberry Pi 400
- Toshiba TBD62083APG driver
- Two Omron G7J-4A-B DC12 relays

Driver inputs are ACTIVE HIGH:
GPIO HIGH = relay energised
GPIO LOW  = relay released
"""

import time
import RPi.GPIO as GPIO

from prova_params import (
    CHANNEL,
    RELAY_BREAK_TIME,
    RELAY_OUTPUTS_ENABLED,
)

# BCM GPIO numbering
RELAY_PINS = {
    1: 17,  # PV1 - Physical pin 11
    2: 27,  # PV2 - Physical pin 13
}

_initialized = False
_selected_channel = None


def relay_setup():
    """Initialise both relay outputs in the OFF state."""
    global _initialized, _selected_channel

    if _initialized:
        return

    GPIO.setmode(GPIO.BCM)

    for pin in RELAY_PINS.values():
        GPIO.setup(pin, GPIO.OUT, initial=GPIO.LOW)

    _initialized = True
    _selected_channel = None

    print("Relay system initialised. Both relays OFF.")


def turn_off():
    """Command both Omron relays OFF."""
    global _selected_channel

    if not _initialized:
        return

    for pin in RELAY_PINS.values():
        GPIO.output(pin, GPIO.LOW)

    _selected_channel = None
    print("Both relays OFF.")


def switch_relay(new_channel):
    """Select PV1 or PV2 using break-before-make switching."""
    global CHANNEL, _selected_channel

    if new_channel not in RELAY_PINS:
        raise ValueError(
            f"Invalid PV channel: {new_channel}. Use 1 or 2."
        )

    relay_setup()

    # Always disconnect both relays first.
    turn_off()

    # Do not energise relays until hardware testing is approved.
    if not RELAY_OUTPUTS_ENABLED:
        raise RuntimeError(
            "Relay activation disabled in prova_params.py."
        )

    # Allow the previous relay to release.
    time.sleep(RELAY_BREAK_TIME)

    try:
        GPIO.output(RELAY_PINS[new_channel], GPIO.HIGH)
    except Exception:
        turn_off()
        raise

    CHANNEL = new_channel
    _selected_channel = new_channel

    print(f"PV{new_channel} relay ON.")


def test_relay(channel=CHANNEL, hold_seconds=2):
    """Test one relay briefly, then release both."""
    global _initialized

    try:
        relay_setup()
        switch_relay(channel)
        time.sleep(hold_seconds)

    finally:
        turn_off()

        if _initialized:
            GPIO.cleanup(list(RELAY_PINS.values()))
            _initialized = False

        print("Relay test finished.")


if __name__ == "__main__":
    # Safe initialisation test; no relay is energised.
    try:
        relay_setup()
        print("GPIO configuration successful.")

    finally:
        turn_off()

        if _initialized:
            GPIO.cleanup(list(RELAY_PINS.values()))

        print("GPIO cleanup complete.")
