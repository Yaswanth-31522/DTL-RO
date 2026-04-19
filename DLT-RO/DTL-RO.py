routes = []
vehicles = []
deliveries = []


# User Management
def register():
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    print("User Registered Successfully")


def login():
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    print("Login Successful")


# Transport Data Input
def add_route():
    start = input("Enter Start Location: ")
    end = input("Enter Destination: ")
    distance = int(input("Enter Distance (km): "))

    routes.append({
        "start": start,
        "end": end,
        "distance": distance
    })

    print("Route Added Successfully")


# Route Optimization
def shortest_route():
    if len(routes) == 0:
        print("No Routes Available")
        return
    shortest = min(routes, key=lambda x: x["distance"])
    print("\nShortest Route")
    print("From:", shortest["start"])
    print("To:", shortest["end"])
    print("Distance:", shortest["distance"], "km")


# Vehicle Management
def add_vehicle():
    name = input("Enter Vehicle Name: ")
    capacity = input("Enter Capacity: ")

    vehicles.append({
        "name": name,
        "capacity": capacity
    })

    print("Vehicle Added Successfully")


# Delivery Scheduling
def schedule_delivery():
    route = input("Enter Route Name: ")
    vehicle = input("Enter Vehicle Name: ")

    deliveries.append({
        "route": route,
        "vehicle": vehicle
    })

    print("Delivery Scheduled Successfully")


# Tracking Module
def track_delivery():
    if len(deliveries) == 0:
        print("No Deliveries Available")
        return

    print("\nTracking Deliveries")
    for d in deliveries:
        print("Route:", d["route"], "| Vehicle:", d["vehicle"])


# Report Generation
def generate_report():
    print("\n------ REPORT ------")
    print("Total Routes:", len(routes))
    print("Total Vehicles:", len(vehicles))
    print("Total Deliveries:", len(deliveries))


# Main Menu
while True:
    print("\n===== DTL-RO SYSTEM =====")
    print("1. Register")
    print("2. Login")
    print("3. Add Route")
    print("4. Find Shortest Route")
    print("5. Add Vehicle")
    print("6. Schedule Delivery")
    print("7. Track Delivery")
    print("8. Generate Report")
    print("9. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        register()

    elif choice == 2:
        login()

    elif choice == 3:
        add_route()

    elif choice == 4:
        shortest_route()

    elif choice == 5:
        add_vehicle()

    elif choice == 6:
        schedule_delivery()

    elif choice == 7:
        track_delivery()

    elif choice == 8:
        generate_report()

    elif choice == 9:
        print("Thank You")
        break

    else:
        print("Invalid Choice")
