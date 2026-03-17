import time
Theatres = {"theatre1": {"film_name":"The Godfather" , "duration":"2h-55m" ,"ticket cost": 120 , "seats":[]},
            
            "theatre2": {"film_name":"Inception" , "duration":"2h-28m" , "ticket cost": 75 , "seats":[]},
            
            "theatre3": {"film_name":"Toy Story" , "duration":"1h-21m" ,"ticket cost": 50 , "seats":[]}}

def display(theatre_choice):
    if theatre_choice == 1:
        print(Theatres["theatre1"])
    
    elif theatre_choice == 2: 
        print(Theatres["theatre2"])
    
    elif theatre_choice == 3:
        print(Theatres["theatre3"])

    elif theatre_choice == 4:
        for key,value in Theatres.items():
            print(key,value)

def booking(seat_choice,theatre_choice,cost):

    if theatre_choice == 1:
        theatre_choice = "theatre1"
    
    elif theatre_choice == 2:
        theatre_choice = "theatre2"

    elif theatre_choice == 3:
        theatre_choice = "theatre3"

    while seat_choice in Theatres[theatre_choice]["seats"]:
        seat_choice = int(input("Seat is booked - Choose another seat(1-15): "))
    
    Theatres[theatre_choice]["seats"].append(seat_choice)

    cost += Theatres[theatre_choice]["ticket cost"]

    return cost

def menu_extra():
    print("\n1) Popcorn --> 22$")
    print("2) Soft_drink --> 18$")
    print("3) Water --> 15$")

def extra(order,cost):
    
    extra_prices = [22,18,15]

    if order == 1:
        cost += extra_prices[order-1]
    elif order == 2:
        cost += extra_prices[order-1]
    elif order == 3:
        cost += extra_prices[order-1]
    return cost

def paying(cost):
    print("Your cost is",cost)
    if cost == 0:
        pass
    else:
        method =input("How would you like to pay(Cash/Visa): ").lower()
        if method == "cash":
            time.sleep(1.8)
            print("We hope our services meet or exceed your expectations.")

        else:
            card_number =int(input("Enter your Visa number: "))
            csv = input("Enter your Visa CSV: ")
            time.sleep(1.8)
            print("\nThank you for your payment")
            print("We hope our services meet or exceed your expectations.")
    cost = 0
    return cost

def main():
    print("="*29)
    print("Welcome to Armageddon Cinema")
    print("="*29)
    print("")
    print("1) Display Theatres")
    print("2) Book a seat")
    print("3) Purchasing (food/drinks)")
    print("4) Paying")
    print("5) Exit")    #   New customer arrived    
    print("6) Quit")    #   Break (No more customers)
    cost = 0
    while True:
        n = int(input("\nChoose operation: "))
        if n == 1:
            theatre_choice = int(input("Select the theatre of your choice to display(1-3 4 display all):"))
            display(theatre_choice)
        elif n == 2:
            theatre_choice = int(input("Choose the theatre you wish to attend (1-3): "))
            seat_choice = int(input("Select The seat(1-15): "))
            cost = booking(seat_choice,theatre_choice,cost)
            print("Your seat has been reserved, sir")
        elif n == 3:
            menu_extra()
            ext = int(input("Select your order: "))
            cost = extra(ext,cost)
            print("Your order has been added sucessfully")
        elif n == 4:
            cost = paying(cost)
        elif n == 5:
            time.sleep(2.5)
            print("Visit us again soon,have a good time")
            cost = 0
        elif n == 6:
            break
main()





