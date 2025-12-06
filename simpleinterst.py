# Function to calculate simple interest
def simple_interest(principal, rate, time):
    """
    Formula: SI = (P * R * T) / 100
    """
    return (p * r * t) / 100

# Hard-coded values
p = 10000   # Principal amount
r = 5            # Interest rate in %
t = 3            # Time in years

# Calculate simple interest
si = simple_interest(principal, rate, time)

# Print results
print("Principal:", principal)
print("Rate of Interest:", rate)
print("Time (years):", time)
print("Simple Interest =", si)