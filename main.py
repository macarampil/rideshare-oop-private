from passenger import PassengerAccount
from driver import DriverAccount
from standard_ride import StandardRide
from premium_ride import PremiumRide
from dispatcher import RideDispatcher

if __name__ == "__main__":

    # Test PassengerAccount
    p1 = PassengerAccount("Rheign")
    p1.top_up_wallet(100)
    p1.pay_for_ride(20)

    # Test DriverAccount
    print("\n--- Driver Accounts---")
    driver = DriverAccount("Jolof Abraham", "BD0-672")
    print(driver.get_rating_info())
    driver.add_rating(4.0)
    driver.add_rating(5.0)
    print(driver.get_rating_info())

    # Mga StandardRide objects na himo namo
    NormalRide1 = StandardRide(5)
    NormalRide2 = StandardRide(10)

    # Mga PremiumRide objects na make namo
    PremiumRide1 = PremiumRide(8, "Dubai Chewy Cookie")
    PremiumRide2 = PremiumRide(15, "Ilocos Empanada")

    # Mga Rides na naa sa list
    friday_night_queue = [NormalRide1, NormalRide2, PremiumRide1, PremiumRide2]

    # I-Process the ride queue
    dispatcher = RideDispatcher()
    dispatcher.process_ride_queue(friday_night_queue)
