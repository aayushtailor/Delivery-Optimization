import heapq


class DeliveryScheduler:

    def __init__(self):
        self.deliveries = []

    def add_delivery(self, priority, parcel):
        heapq.heappush(
            self.deliveries,
            (priority, parcel)
        )

    def show_schedule(self):

        if not self.deliveries:
            print("\nNo deliveries available.")
            return

        print("\nDelivery Schedule:\n")

        temp = self.deliveries.copy()

        while temp:
            priority, parcel = heapq.heappop(temp)

            print(
                f"Parcel: {parcel} | Priority: {priority}"
            )