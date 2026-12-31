def ft_water_reminder():
    reminder = int(input("Days since last watering: "))
    if reminder <= 2:
        print("Plants are fine")
    else:
        print("Water the plants!")
