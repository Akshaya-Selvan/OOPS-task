class Vechicle:
    def __init__(self,vehicle_number,rent_per_day):
        self.__vehicle_number=vehicle_number
        self.rent_per_day=rent_per_day
    def get_vehicle_number(self);
        return self.__vehicle_number
    def calculate_rent(self,days):
        return self.rent_per_day * days
    def display_details(self):
        print(f"Vehicle Number: {self.get_vehicle_number()}")
        print(f"Rent per Day: ₹{self.rent_per_day}")
class Car(Vechicle):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats):
        super().__init__(vehicle_number, rent_per_day)  # Calls Vehicle's constructor
        self.number_of_seats = number_of_seats
    def display_details(self):
        super().display_details()
        print(f"Number of Seats: {self.number_of_seats}")

class Electricar(Car):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats, battery_capacity):
        super().__init__(vehicle_number, rent_per_day, number_of_seats)  # Calls Car's constructor
        self.battery_capacity = battery_capacity
    def display_details(self):
        super().display_details()
        print(f"Battery Capacity: {self.battery_capacity} kWh")
ecar = ElectricCar("TN-38-AB-1234", 2500, 5, 75)

print("--- Electric Car Details ---")
ecar.display_details()
days = 4
total_cost = ecar.calculate_rent(days)
print(f"Total Rental Cost for {days} days: ₹{total_cost}")