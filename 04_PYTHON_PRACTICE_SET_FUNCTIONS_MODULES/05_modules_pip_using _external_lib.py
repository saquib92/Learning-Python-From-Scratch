# 5. Modules and Pip – Using External Libraries

# 1. Import the math module and use it to:
# 1. Find the square root of 144
# 2. Calculate sin(90°) (hint: use math.radians())

import math
import requests

sqrt_value = math.sqrt(144)
print("sqrt(144) =", sqrt_value)

angle_degrees = 90
angle_radians = math.radians(angle_degrees)
sin_value = math.sin(angle_radians)

print("sin(90°) =", sin_value)

# Install and import the requests module (if available) and use it to fetch data from "https://api.github.com"


data = requests.get("https://api.github.com")
print(data)
