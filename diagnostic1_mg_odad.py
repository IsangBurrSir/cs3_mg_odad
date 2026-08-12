earth_weight = float(input("Enter your weight on Earth (in kilograms): "))
destination = input("Enter your destination (Moon, Mars, Jupiter): ")

def calculate_space_weight(earth_weight, destination):
    if destination.lower() == "moon":
        moon_weight = earth_weight * 0.16
        return moon_weight
    elif destination.lower() == "mars":
        mars_weight = earth_weight * 0.38
        return mars_weight
    elif destination.lower() == "jupiterr":
        jupiter_weight = earth_weight * 2.34
        return jupiter_weight
    else:        
        return print("Invalid Destination")

calculate_space_weight(earth_weight, destination)
# I swear if the solution was just a few letters away, I'm gonna be so mad.





