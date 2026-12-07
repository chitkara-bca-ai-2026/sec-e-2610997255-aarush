
import numpy as np

# 1. Create NumPy Array
n = int(input("How many readings do you want to enter? "))

readings = []

for i in range(n):
    value = float(input(f"Enter reading {i+1}: "))
    readings.append(value)

arr = np.array(readings)

# 2. Display Array Details
print("\n--- Array Details ---")
print("Original Readings:", arr)
print("Dimensions (ndim):", arr.ndim)
print("Shape:", arr.shape)
print("Total Items (size):", arr.size)
print("Data Type (dtype):", arr.dtype)

# 3. Create Baseline Array
baseline = np.zeros(n)
print("Baseline (Zero):", baseline)

# 4. Adjust Readings
offset = float(input("\nEnter adjustment value to add: "))
multiplier = float(input("Enter multiplier value to scale: "))

# 5. Vectorized Arithmetic
adjusted = arr + offset
print("\n--- Adjusted Arrays ---")
print("After adding", offset, ":", adjusted)

scaled = adjusted * multiplier
print("After multiplying by", multiplier, ":", scaled)

print("\nScientific Data Processing Completed!")
