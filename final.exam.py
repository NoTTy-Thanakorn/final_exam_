class Person():
        def __init__(self, name):
                self.name = name
        
        def introduce(self):
                print(f"Hi, I'm {self.name}.")

class Customer(Person):
        def __init__(self, name, address = ''):
                super().__init__(name)
                self.address = address

        def place_order(item):
                return DeliveryOrder()

class Driver(Person):
        def __init__(self, name, vehicle, item):
                super().__init__(name)
                self.vehicle = vehicle
                self.item = item
        
        def deliver(self):
                print(f"{self.name} is delivering {self.item} to Alice using {self.vehicle}")

class DeliveryOrder():
        def __init__(self, customer, item, driver, status = "preparing"):
                self.customer = customer
                self.item = item
                self.driver = driver
                self.status = status
                

        # def assign_driver(driver):
        #         return Driver(driver)
        

        def summary(self):
                print (f"Order Summary:")
                print (f"Item: {self.item}")
                print (f"Customer: {self.customer.name}")
                print (f"Status: {self.status}")
                print (f"Driver: {self.driver}")
              
                        
                        



c1 = Customer('Alice')
c1.introduce()

c2 = Customer('Bob')
c2.introduce()

d1 = Driver('David', ' motorcycle', 'Labtob')
d2 = Driver('David', ' motorcycle', 'Headphone')
d1.introduce()
print()

order1 = DeliveryOrder(c1, 'Labtob', d1.name)
order1.summary()
print()
order2 = DeliveryOrder(c2, 'Headphone', d1.name)
order2.summary()

print()
d1.deliver()
d2.deliver()
print()


print("Final Status:")
print("Order for Laptop → delivered")
print('Order for Headphones → delivered')











