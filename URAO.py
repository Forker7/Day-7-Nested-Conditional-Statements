print("Welcome to Patkao Driver!")
choice1 = int(input("Choose Your Vehicle Type:\n1. Bike\n2. Car\n Enter Choice (1/2): \n"))

if choice1 == 1:
    bike_type = int(input("Choose Your Bike Type:\n1. Honda Bike\n2. Royal(Bullet) Bike\n Enter Choice (1/2): \n"))
    if bike_type == 1:
        print("You have chosen a Honda Bike, Your bike is comming to kidnap you🔪.")
    elif bike_type == 2:
        print("You have chosen a Royal(Bullet) Bike,, Your bike is comming to kidnap you🔪.")
    else:
        print("Invalid Bike Type Choice.")

elif choice1 == 2:
    car_type = int(input("Choose Your Car Type:\n1. Tata Nano\n2. BMW M5\n Enter Choice (1/2): \n"))
    if car_type == 1:
        print("You have chosen a Tata Nano Car, Your car is comming to kidnap you🔪.")
    elif car_type == 2:
        print("You have chosen a BWM M5 Car, Your car is comming to kidnap you🔪.")
    else:
        print("Invalid Car Type Choice.")

else:
    print("Invalid Vehicle Type Choice.")