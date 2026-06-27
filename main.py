class BankAccount:
    def __init__(self,account_number:str,initial_balance:float=0.0):
        self.account_number=account_number
        # Encapsulation: __balance is private to protect it from direct modification
        self.__balance=max(0.0,initial_balance)

    # Getter method to access the private balance
    def get_balance(self)->float:
        return self.__balance

    # Setter method to modify the balance internally with validation
    def _set_balance(self,amount:float):
        self.__balance=amount

    def deposit(self,amount:float)->str:
        if amount>0:
            self.__balance+=amount
            return f"Deposited ${amount:.2f}. New balance: ${self.__balance:.2f}"
        return "Invalid deposit amount."

    def withdraw(self, amount:float)-> str:
        if amount<= 0:
            return "Invalid withdrawal amount."
        if amount>self.__balance:
            return "Insufficient funds."

        self.__balance-=amount
        return f"Withdrew ${amount:.2f}. New balance: ${self.__balance:.2f}"

class SavingsAccount(BankAccount):
    def __init__(self,account_number:str,initial_balance:float,interest_rate:float):
        super().__init__(account_number,initial_balance)
        self.interest_rate=interest_rate  # e.g., 0.05 for 5%

    def calculate_and_add_interest(self)->str:
        interest=self.get_balance()*self.interest_rate
        self.deposit(interest)
        return f"Interest of ${interest:.2f} added at rate {self.interest_rate*100}%."

class CurrentAccount(BankAccount):
    def __init__(self,account_number:str,initial_balance:float,min_balance:float):
        super().__init__(account_number,initial_balance)
        self.min_balance=min_balance

    # Polymorphism: Overriding the withdrew method to enforce minimum balance rule
    def withdraw(self,amount:float)->str:
        if amount<=0:
            return "Invalid withdrawal amount."

        # Check if withdrawal drops the balance below the required minimum
        if self.get_balance()-amount<self.min_balance:
            return f"Transaction denied. Must maintain a minimum balance of ${self.min_balance:.2f}."

        # Use protected setter logic if valid
        new_balance=self.get_balance()-amount
        self._set_balance(new_balance)
        return f"Withdrew ${amount:.2f}. New balance: ${new_balance:.2f}"

# --- Execution Example ---
print("--- PROBLEM 1: BANK ACCOUNT---")
savings = SavingsAccount("SAV123", 1000.0, 0.05)
print(savings.deposit(200))
print(savings.calculate_and_add_interest())

current = CurrentAccount("CUR456", 500.0, 100.0)
print(current.withdraw(450))  # Should fail due to min balance
print(current.withdraw(300))  # Should succeed

class Employee:
    def __init__(self,name:str,base_salary:float):
        self.name=name
        self.base_salary=base_salary

    def calculate_salary(self)->float:
        return self.base_salary

class RegularEmployee(Employee):
    def __init__(self,name:str,base_salary:float,allowance:float):
        super().__init__(name,base_salary)
        self.allowance=allowance

    # Polymorphism: Base salary plus fixed allowances
    def calculate_salary(self)->float:
        return self.base_salary+self.allowance

class ContractEmployee(Employee):
    def __init__(self,name:str,hourly_rate:float,hours_worked:int):
        # Contract employees don't have a fixed monthly base salary initially
        super().__init__(name,base_salary=0.0)
        self.hourly_rate=hourly_rate
        self.hours_worked=hours_worked

    # Polymorphism: Hourly rate multiplied by hours worked
    def calculate_salary(self)->float:
        return self.hourly_rate*self.hours_worked

class Manager(Employee):
    def __init__(self,name:str,base_salary:float,bonus:float):
        super().__init__(name,base_salary)
        self.bonus=bonus

    # Polymorphism: Base salary plus performance bonuses
    def calculate_salary(self)->float:
        return self.base_salary+self.bonus

# --- Execution Example ---
print("\n--- PROBLEM 2: EMPLOYEE MANAGEMENT---")
employees = [
    RegularEmployee("Alice", 3000, 500),
    ContractEmployee("Bob", 25, 160),
    Manager("Charlie", 6000, 1500)
]

# Demonstrating polymorphism in a loop
for emp in employees:
    print(f"Employee: {emp.name} | Calculated Salary: ${emp.calculate_salary():.2f}")

class Vehicle:
    def __init__(self,model:str,rental_rate:float):
        self.model=model
        self.rental_rate=rental_rate  # Base rate per day

    def calculate_rental(self,days:int)->float:
        return self.rental_rate*days

class Car(Vehicle):
    def __init__(self,model:str,rental_rate:float,car_type:str):
        super().__init__(model,rental_rate)
        self.car_type=car_type  # e.g., "Luxury", "Economy"

    # Polymorphism: Luxury cars add a premium flat surcharge
    def calculate_rental(self,days:int)->float:
        base_cost=super().calculate_rental(days)
        surcharge=50.0 if self.car_type.lower()=="luxury" else 0.0
        return base_cost+surcharge

class Bike(Vehicle):
    # Polymorphism: Bikes get a 10% discount if rented for more than 5 days
    def calculate_rental(self,days:int)->float:
        base_cost=super().calculate_rental(days)
        if days>5:
            base_cost*=0.90  # 10% off
        return base_cost

class Truck(Vehicle):
    def __init__(self,model:str,rental_rate:float,cargo_capacity_tons:float):
        super().__init__(model,rental_rate)
        self.cargo_capacity_tons=cargo_capacity_tons

    # Polymorphism: Trucks charge an extra flat fee per ton of capacity
    def calculate_rental(self,days:int)->float:
        base_cost=super().calculate_rental(days)
        capacity_fee=self.cargo_capacity_tons*20.0
        return base_cost+capacity_fee

# --- Execution Example ---
print("\n--- PROBLEM 3: VEHICLE RENTAL---")
vehicles = [
    Car("Sedan", 40.0, "Economy"),
    Car("Sports Coupe", 100.0, "Luxury"),
    Bike("Mountain Bike", 15.0),
    Truck("Heavy Hauler", 150.0, cargo_capacity_tons=3.5)
]
rental_days=7

# Demonstrating polymorphism across different vehicle calculations
for vehicle in vehicles:
    cost=vehicle.calculate_rental(rental_days)
    print(f"Vehicle: {vehicle.model} | Total cost for {rental_days} days: ${cost:.2f}")
    







