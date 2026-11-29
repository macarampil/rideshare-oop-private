from base_ride import Ride

class StandardRide(Ride):

    def __init__(self, distance_km, is_completed=False):
        super().__init__(distance_km, is_completed)
        self.__base_rate = 5.00

    def calculate_fare(self):
        return self.__base_rate + (self.distance_km * 1.50)

    def start_ride(self):
        print(f"\nStarting Standard Ride for {self.distance_km} km...")

    def complete_ride(self):
        print("=== STANDARD RECEIPT ===")
        print(f"Fare: Php{self.calculate_fare():.2f}\n")
