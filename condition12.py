km = float(input("Enter distance in kilometers: "))
hour = int(input("Enter hours: "))

fare = 100 + (40 *km)
if hour >= 22 or hour < 6:
    fare = fare + (fare * 0.20)
    
    print("Final fare: Rs", fare)