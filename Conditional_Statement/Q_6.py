distance = 50
if distance <4:
    transport = "Walk"
elif distance <=15:
    transport = "Bike"
else:
    transport = "Car"

print("Ai recommends yout the transport of", transport)