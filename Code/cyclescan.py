
"""
Automatic measurement entry point for the
SERIS PROVA 210 two-Omron-relay system.
"""

from prova_params import (
    autorun,
    RELAY_OUTPUTS_ENABLED,
)


def main():

    # Check whether automatic measurements are enabled.
    if not autorun:
        print("Autorun disabled in prova_params.py.")
        print("No measurements will be taken.")
        return

    # Prevent measurements before relay hardware validation.
    if not RELAY_OUTPUTS_ENABLED:
        print("Relay outputs are disabled.")
        print("Automatic measurements will not start.")
        return

    # Import hardware-dependent modules only when enabled.
    from Prova_210_serial_comm import (
        establish_comms,
        cycle_autoscan,
    )
    from relay_code import relay_setup, turn_off

    try:
        print("Starting automatic PROVA measurements...")

        # Initialise both relays OFF.
        relay_setup()

        # Establish communication with the PROVA 210.
        establish_comms()

        # Begin scheduled PV1/PV2 measurements.
        cycle_autoscan()

    except KeyboardInterrupt:
        print("Automatic measurement interrupted.")

    finally:
        # Ensure both relays are commanded OFF.
        turn_off()
        print("Automatic measurement stopped.")
        print("Both relays OFF.")


if __name__ == "__main__":
    main()
