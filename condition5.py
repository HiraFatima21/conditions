temperature = int(input("Enter the temperature in Celsius: "))
if temperature < 10:
    print("Cold, wear a jacket.")
elif temperature <= 25:
    print("Pleasant")
elif temperature <= 35:
    print("warm")
else:
    print("Very Hot, stay hydrated.")