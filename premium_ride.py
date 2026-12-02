from base_ride import Ride

class PremiumRide(Ride): # premium ride for vip ride that adds complimentary snacks for passnger
    def __init__(self, distance_km, snack): # sets up the distance and the snack for the premium ride
        super().__init__(distance_km, is_completed=True) # gets the distance_km from the prent Ride class
        self.__complimentary_snack = snack # private snack attribute
        self.__premium_base_rate = 15.0 # private base rate for premium rides

    def calculate_fare(self): # computes the total premium ride
        return self.__premium_base_rate + (self.distance_km * 3.00) # adds base rate and 3.00 per km

    def start_ride(self): # shows message when premium ride starts
        print("\n------------\nStarting Premium Ride.... Enjoy your snack!")

    def complete_ride(self): # prints the vip receipt w fare and snack
        print(f"\n=== VIP RECEIPT ===\nFare: Php {self.calculate_fare():.2f}")
        print(f"Complimentary Snack: {self.__complimentary_snack}")
