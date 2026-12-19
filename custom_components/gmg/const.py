"""Constants for the Green Mountain Grill integration."""

DOMAIN = "gmg"
CONF_GRILL_NAME = "grill_name"
CONF_SERIAL_NUMBER = "serial_number"

FIRE_STATE_RUNNING = 3

FIRE_STATES = {
    0: "Off",
    1: "Default",
    2: "Startup",
    3: "Running",
    4: "Cool Down",
    5: "Fail",
}

WARN_BIT_LOW_PELLETS = 0x80

WARN_STATES = {
    0x01: "Fan Overloaded",
    0x02: "Auger Overloaded",
    0x04: "Ignitor Overloaded",
    0x08: "Low Voltage",
    0x10: "Fan Disconnected",
    0x20: "Auger Disconnected",
    0x40: "Ignitor Disconnected",
    0x80: "Low Pellets",
}


def decode_warn_state(raw_value: int) -> list[str]:
    """Decode GMG byte-24 warning bitmask into active warning labels."""
    if raw_value == 0:
        return []
    active = [label for bit, label in WARN_STATES.items() if raw_value & bit]
    if not active or (raw_value & ~0xFF):
        active.append(f"Warning ({raw_value})")
    return active
