class Graph:
    def __init__(self):
        self.graph = {}

    def add_location(self, location):
        if location not in self.graph:
            self.graph[location] = {}

    def add_road(self, source, destination, distance):
        self.add_location(source)
        self.add_location(destination)

        self.graph[source][destination] = distance
        self.graph[destination][source] = distance

    def display_network(self):
        print("\nDelivery Network:\n")

        for location in self.graph:
            print(f"{location} -> {self.graph[location]}")