"""Calculate pulse timing from frequency and duty cycle. No hardware I/O."""
import argparse
import math


def timing(hz, percent):
    """Return period in milliseconds and high time in microseconds."""
    if not math.isfinite(hz) or hz <= 0:
        raise ValueError("Frequency must be positive and finite.")
    if not 0 <= percent <= 100:
        raise ValueError("Duty cycle must be between 0 and 100 percent.")
    period_ms = 1000 / hz
    return period_ms, period_ms * (percent / 100) * 1000


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frequency_hz", type=float)
    parser.add_argument("duty_percent", type=float)
    args = parser.parse_args()
    try:
        period, high = timing(args.frequency_hz, args.duty_percent)
    except ValueError as error:
        parser.error(str(error))
    print(f"Period = {period:g} ms")
    print(f"High time = {high:g} µs")
