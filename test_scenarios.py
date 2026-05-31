TEST_SCENARIOS = {
    "Dead Battery": {
        "facts": {
            "no_crank": 3,
            "dim_lights": 3,
            "clicking_sound": 2,
        },
        "expected": "Dead battery",
    },
    "Alternator Fault": {
        "facts": {
            "battery_warning_light": 2,
            "dim_lights": 2,
            "engine_stalls": 1,
        },
        "expected": "Alternator charging fault",
    },
    "Critical Overheating": {
        "facts": {
            "overheating": 3,
            "steam_from_engine": 3,
            "coolant_warning": 2,
        },
        "expected": "Critical overheating condition",
    },
    "Head Gasket Failure": {
        "facts": {
            "overheating": 3,
            "white_smoke": 3,
            "coolant_loss": 2,
            "sweet_smell": 2,
        },
        "expected": "Head gasket failure",
    },
    "Unsafe Brake Condition": {
        "facts": {
            "soft_brake_pedal": 3,
            "long_braking_distance": 3,
            "brake_warning_light": 2,
        },
        "expected": "Unsafe brake condition",
    },
    "Wheel Alignment": {
        "facts": {
            "car_pulls_one_side": 2,
            "uneven_tyre_wear": 2,
        },
        "expected": "Wheel alignment problem",
    },
    "Transmission Slip": {
        "facts": {
            "delayed_gear_shift": 2,
            "transmission_slip": 2,
        },
        "expected": "Low transmission fluid",
    },
    "AC Refrigerant Low": {
        "facts": {
            "ac_not_cooling": 2,
            "ac_compressor_cycles": 2,
        },
        "expected": "Low AC refrigerant",
    },
}
