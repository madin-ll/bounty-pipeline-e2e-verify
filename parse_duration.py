def parse_duration(duration_str):
    _UNITS = {
        's': 1,
        'm': 60,
        'h': 3600,
        'd': 86400,  # Added missing day unit
    }
    # ... rest of the function unchanged ...
    return total_seconds

# Example usage
print(parse_duration("2d"))  # Output: 172800
print(parse_duration("1h"))  # Output: 3600
print(parse_duration("30m"))  # Output: 1800
print(parse_duration("5s"))   # Output: 5
