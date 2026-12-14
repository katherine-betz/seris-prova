# User-adjustable settings for the PROVA 210 / two-Omron-relay system.

# Single-channel measurements default to PV1.
CHANNEL = 1
CYCLE_AUTOSCAN_CHANNELS = [1, 2]

# PROVA 210 scan parameters (original values retained).
time_delay = 100
sampling_time = 20
scan_current_begin = 0
scan_current_end = 5
cell_area = 1
irradiance = 50
single_test_point = 10
low_power_alarm = 10

# Measurement schedule.
CYCLE_SCAN_PERIOD = 5  # minutes between cycle start times
CYCLE_START_HOUR = 7
CYCLE_END_HOUR = 20
RELAY_SETTLE_TIME = 5.0  # seconds after selecting a relay
RELAY_BREAK_TIME = 1.0   # seconds with BOTH relay coils commanded off
PROVA_SCAN_TIMEOUT = 90.0  # seconds including acknowledgement and data transfer

# SAFETY GATES: leave False until coil-only tests and hardware safety review.
# Enabling GPIO outputs is NOT a substitute for hardware interlocking.
RELAY_OUTPUTS_ENABLED = False
# Keep unattended automatic scanning disabled during migration/testing.
autorun = False

# Legacy compatibility settings.
SESSION_NAME = "default_session_"
SESSION_NUMBER = 1
