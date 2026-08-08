from abc import ABC, abstractmethod
class Restaurant(ABC):
  def __init__(self, customer_name, order_price):
    self.__customer_name = customer_name
    self.__order_price = order_price

  def get_customer_name(self):
    return self.__customer_name

  def get_order_price(self):
    return self.__order_price

  @abstractmethod
  def prepare_food(self):
    pass

  @abstractmethod
  def calculate_bill(self):
    pass

class PizzaRestaurant(Restaurant):
  def __init__(self, customer_name, order_price, pizza_size):
    super().__init__(customer_name, order_price)
    self.pizza_size = pizza_size


  def prepare_food(self):
    print("Pizza is being prepared.")

  def calculate_bill(self):
    total = self.get_order_price()
    if total  >= 3000:
      discount = total * 0.20
      total_bill = total - discount
      print(f"customer: {self.get_customer_name()}")
      print(f"Total bill: {total_bill}")
    else:
      print(f"customer: {self.get_customer_name()}")
      print(f"Total bill: {total}")

#............Burger Restaurant ..........

class BurgerRestaurant(Restaurant):
  def __init__(self, customer_name, order_price, burger_type, fries):
    super().__init__(customer_name, order_price)
    self.burger_type = burger_type
    self.fries = fries

  def prepare_food(self):
    print("Burger is being prepared.")

  def calculate_bill(self):
    total = self.get_order_price()
    if total <= 2000:
      discount = total * 0.10
    else:
      discount = 0
    total_bill = total - discount
    print("burger bill is calculate")
    print(f"customer: {self.get_customer_name()}")
    print(f"Total bill: {total_bill}")

#...........Chines Restaurant .............

class ChineseRestaurant(Restaurant):
  def __init__(self, customer_name, order_price, Noodle_tye):
    super().__init__(customer_name, order_price)
    self.Noodle_tye = Noodle_tye

  def prepare_food(self):
    print("Chinese food is being prepared.")

  def calculate_bill(self):
    total = self.get_order_price()
    if total >= 2000:
      discount = total * 0.10
    else:
      discount = 0
    total_bill = total - discount
    print("Chinese food bill is calculate")
    print(f"customer: {self.get_customer_name()}")
    print(f"Total bill: {total_bill}")


P = PizzaRestaurant("Aliya", 2400, "large size")
P.prepare_food()
P.calculate_bill()
print("-"*10)
B = BurgerRestaurant("Aliya", 1000, "zinger", "large")
B.prepare_food()
B.calculate_bill()
print("-"*10)
C = ChineseRestaurant("Aliya", 1500, "chow Mein") # Removed extra 'medium' argument
C.prepare_food()
C.calculate_bill()

