
"""
Perform one PV1 -> PV2 measurement cycle.

Uses the two-Omron-relay system and PROVA 210.
"""

import time
from datetime import datetime

from prova_params import (
    CYCLE_AUTOSCAN_CHANNELS,
    RELAY_SETTLE_TIME,
    RELAY_OUTPUTS_ENABLED,
)


def main():

    print("===================================")
    print("Starting single measurement cycle")
    print("===================================")

    # Prevent accidental relay activation.
    if not RELAY_OUTPUTS_ENABLED:
        print("ERROR: Relay outputs are disabled.")
        print("No measurements will be taken.")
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
        # Initialise relay system.
        relay_setup()

        # Connect to PROVA 210.
        establish_comms()

        # Measure PV1 followed by PV2.
        for channel in CYCLE_AUTOSCAN_CHANNELS:

            print(f"Starting PV{channel} measurement")

            try:
                # Select PV module.
                switch_relay(channel)

                # Wait for contacts to settle.
                time.sleep(RELAY_SETTLE_TIME)

                # Record measurement timestamp.
                measurement_time = datetime.now()

                # Perform PROVA scan.
                data = autoscan()

                # Decode measurement data.
                decoded = decode_curve(
                    data,
                    channel=channel,
                    sample_num=1,
                    date_time=measurement_time
                )

                # Save CSV file.
                write_PV_data(
                    data=decoded,
                    channel=channel,
                    date_time=measurement_time
                )

                # Save I-V graph.
                graph_PV_data(
                    sample_num=1,
                    data=decoded,
                    channel=channel,
                    date_time=measurement_time
                )

                print(f"PV{channel} measurement saved.")

            finally:
                # Disconnect after each scan.
                turn_off()

        # Upload both measurements to GitHub.
        print("Uploading measurements...")
        upload_data()

        print("===================================")
        print("Measurement cycle completed")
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
