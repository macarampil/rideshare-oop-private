class PassengerAccount:
    def __init__(self, name,):
        self.name = name
        self.__wallet_balance = 0.0

    def top_up_wallet(self, amount):
        if amount < 0:
            raise ValueError("Top-up amount CANNOT be negative")
        self.__wallet_balance += amount

    def pay_for_ride(self, fare_amount):
        if fare_amount < 0:
            raise ValueError("Fare amount CANNOT be negative")
        if fare_amount > self.__wallet_balance:
            raise ValueError("Insufficient funds! Please top up.")
        self.__wallet_balance -= fare_amount
        print(f"\n**Remaining balance for {self.name}: PHP {self.__wallet_balance}**\n")

