def convert_temperature(temp, unit):
    if unit == 'F':
        converted = (temp - 32) * 5 / 9
    elif unit == 'C':
        converted = (temp * 9 / 5) + 32
    else:
        raise ValueError("Unit must be either 'F' or 'C'")
    return round(converted, 2)

print("100°C is", convert_temperature(100, 'C'), "°F")
print("32°F is", convert_temperature(32, 'F'), "°C")