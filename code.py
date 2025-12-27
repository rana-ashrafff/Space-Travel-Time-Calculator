planets = {
    "mercury": 57.9,
    "venus": 108.2,
    "earth": 149.6,
    "mars": 227.9,
    "jupiter": 778.5,
    "saturn": 1434,
    "uranus": 2871,
    "neptune": 4495
}

print("Space travel time calculater")

print("\n Available planets : ")
for planet in planets:
    print("-",planet)

start = input("\n Enter the starting planet : ").lower()    
end = input("\n Enter the ending planet : ").lower()

if start in planets and end in planets:
    speed = float(input("\n Enter the speed of your spaceship in km/s : "))

    distance = abs(planets[end] - planets[start]) * 1_000_000
    time_seconds = distance / speed
    time_days = time_seconds / (60 * 60 * 24)
    time_years = time_days / 365.25

    print(f"\nTravel time from {start.capitalize()} to {end.capitalize()}:")
    print(f"{time_days:.2f} days")
    print(f"{time_years:.2f} years")

else:
    print("\nInvalid planet name")    
