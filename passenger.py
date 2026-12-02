class PassengerAccount:
    def __init__(self, name): # passenger info
        self.name = name
        self.__wallet_balance = 0.0 # the passengers private wallet

    def top_up_wallet(self, amount):  # to add mone to passangers priv wallet
        if amount < 0: # checks if this condition is met
            raise ValueError("Top-up amount CANNOT be negative") # shows value error when its negative
        self.__wallet_balance += amount  # adds the amount i passed onto the passengers current priv wallet balance

    def pay_for_ride(self, fare_amount): # payment after the ride
        if fare_amount < 0: # checks if this condition is met
            raise ValueError("Fare amount CANNOT be negative") # will show value error when its negative 
        if fare_amount > self.__wallet_balance: # checks if this condition is met
            raise ValueError("Insufficient funds! Please top up.") # will show value error and ask to top up
        self.__wallet_balance -= fare_amount # subtracts from priv wallet to pay
        print(f"\n**Remaining balance for {self.name}: PHP {self.__wallet_balance}**\n") # shows the remaining balance of the passenger

