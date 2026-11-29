from graph import Graph
from shortest_path import dijkstra
from traversal import bfs, dfs
from delivery_scheduler import DeliveryScheduler

network = Graph()
scheduler = DeliveryScheduler()

# Sample Network
network.add_road("Warehouse", "Hospital", 4)
network.add_road("Warehouse", "Mall", 7)
network.add_road("Hospital", "University", 5)
network.add_road("University", "Airport", 2)
network.add_road("Mall", "Airport", 3)
network.add_road("Airport", "Railway Station", 6)
network.add_road("Hospital", "Market", 4)
network.add_road("Market", "Bus Stand", 2)
network.add_road("Bus Stand", "Office Park", 3)
network.add_road("Office Park", "Sector21", 4)

while True:

    print("\n==============================")
    print("Smart Delivery Route Optimizer")
    print("==============================")

    print("1. View Network")
    print("2. Find Shortest Route")
    print("3. BFS Traversal")
    print("4. DFS Traversal")
    print("5. Add Delivery Request")
    print("6. View Delivery Schedule")
    print("7. Exit")

    choice = input("\nEnter choice: ")

    if choice == "1":

        network.display_network()

    elif choice == "2":

        start = input("Source: ")
        end = input("Destination: ")

        if start not in network.graph or end not in network.graph:
            print("Invalid Location")
            continue

        path, distance = dijkstra(network.graph, start, end)

        if path:
            print("\nShortest Route:")
            print(" -> ".join(path))
            print("Total Distance:", distance)
        else:
            print("No route found!")

    elif choice == "3":

        start = input("Start Location: ")

        if start not in network.graph:
            print("Invalid Location")
            continue

        print("\nBFS Traversal:")
        print(bfs(network.graph, start))

    elif choice == "4":

        start = input("Start Location: ")

        if start not in network.graph:
            print("Invalid Location")
            continue

        print("\nDFS Traversal:")
        print(dfs(network.graph, start))

    elif choice == "5":

        parcel = input("Parcel Name: ")
        priority = int(input("Priority (1 = Highest Priority): "))

        scheduler.add_delivery(priority, parcel)

        print("Delivery Added Successfully!")

    elif choice == "6":

        scheduler.show_schedule()

    elif choice == "7":

        print("Exiting...")
        break

    else:

        print("Invalid Choice")
