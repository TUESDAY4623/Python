print("for airlindia enter {Ai}")
print ("for emirates enter {Em}")
airline=input("enter the airline")
luggage_weight=int(input("Weight of luggage"))
if (airline == 'Ai'):
    AI_weight_limit=30
    if (luggage_weight <= AI_weight_limit):
        print('Luggage can be safely carried on the plane')
    else:
        print('Luggage exceeds the weight limit for AirIndia')
elif(airline == 'Em'):
    Em_weight_limit=35
    if (luggage_weight <= Em_weight_limit):
        print('Luggage can be safely carried on the plane')
    else:
        print('Luggage exceeds the weight limit for Emirates')
else:
    print('Invalid airline')