Runway = input("Enter condition")
Fuel_Status = input("Enter fuel status")
if (Runway == "free"):
   print("Land")
elif (Fuel_Status == "low"):
   print("Emergency landing")
else:
   print("Circle in the air")

