temperature = int(input("Enter today's temperature in Celius: "))


if temperature < 20:
    outfit = "jacket"
    print("It is cold today.")
    print("Wear a", outfit)
else:
    outfit = "t-shirt"
    print("It is warm today")
    print("Wear a", outfit)


is_raning = input("Is it raning today(yes/no): ")


if is_raning == "yes":
    print("Bring an umbrella!")


wind_speed = int(input("Enter the wind speed in km/h: "))


if wind_speed > 30:
    needs_windbreakers = "yes"
    print("It is windy today.")
    print("Wear windbreaker needed over you", outfit)
else:
    needs_windbreakers = "no"
    print("It is calm today.")
    print("No windbreaker needed over you", outfit)


has_puddles = input("Are there puddles on the ground (yes/no): ")


if has_puddles == "yes":
    shoes = "boots"
    print("The ground is wet.")
    print("Wear", shoes)
else:
    shoes = "sneekers"
    print("The ground is dry")
    print("Wear", shoes)