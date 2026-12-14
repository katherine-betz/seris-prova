
"""
Record one measurement from the selected PV module.

Uses the two-Omron-relay system and PROVA 210.
"""

import time
from datetime import datetime

from prova_params import (
    CHANNEL,
    RELAY_SETTLE_TIME,
    RELAY_OUTPUTS_ENABLED,
)


def main():

    print("===================================")
    print(f"Starting PV{CHANNEL} measurement")
    print("===================================")

    # Prevent measurements before hardware validation.
    if not RELAY_OUTPUTS_ENABLED:
        print("ERROR: Relay outputs are disabled.")
        print("No measurement will be taken.")
        return

    from relay_code import (
        relay_setup,
        switch_relay,
        turn_off,
    )

    from Prova_210_serial_comm import (
        establish_comms,
        autoscan,
        decode_curve,
        write_PV_data,
        graph_PV_data,
        upload_data,
    )

    try:
        # Initialise both relays OFF.
        relay_setup()

        # Connect to PROVA 210.
        establish_comms()

        try:
            # Select the requested PV module.
            switch_relay(CHANNEL)

            # Wait for relay contacts to settle.
            time.sleep(RELAY_SETTLE_TIME)

            # Record measurement timestamp.
            measurement_time = datetime.now()

            # Perform one PROVA scan.
            data = autoscan()

        finally:
            # Disconnect immediately after scanning,
            # including if the scan fails.
            turn_off()

        # Decode the measurement.
        decoded = decode_curve(
            data,
            channel=CHANNEL,
            sample_num=1,
            date_time=measurement_time
        )

        # Save CSV measurement data.
        write_PV_data(
            data=decoded,
            channel=CHANNEL,
            date_time=measurement_time
        )

        # Save I-V graph.
        graph_PV_data(
            sample_num=1,
            data=decoded,
            channel=CHANNEL,
            date_time=measurement_time
        )

        # Upload results to GitHub.
        upload_data()

        print("===================================")
        print(f"PV{CHANNEL} measurement completed")
        print("===================================")

    except Exception as e:
        print("MEASUREMENT ERROR:")
        print(e)
        raise

    finally:
        # Ensure both relays are commanded OFF.
        turn_off()
        print("Both relays OFF.")


if __name__ == "__main__":
    main()
