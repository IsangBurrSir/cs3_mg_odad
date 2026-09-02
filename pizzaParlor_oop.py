class pizza:
    def __init__(self, toppings, base_price, total_price):
        self.toppings = toppings
        self.base_price = base_price
        self.total_price = base_price + extra_toppings(extra_toppings)

    def display_info(self):
        print(f"toppings: {self.toppings},Base Price: {self.base_price},Total Price: {self.total_price:.2f}")

def extra_toppings(xtra_toppings):
    if extra_toppings == 1:
        return 1.50
    elif extra_toppings == 2:
        return 3.00
    elif extra_toppings == 3:
        return 4.50
    else:
        return 0.00


pizza_customer1 = pizza(("Pepperoni", "Mushrooms"), 10.00, extra_toppings(2))
pizza_customer2 = pizza(("Pepperoni"), 10.00, extra_toppings(1))
pizza_customer3 = pizza(("None"), 10.00, extra_toppings(0))
print(pizza_customer1.display_info())
print(pizza_customer2.display_info())
print(pizza_customer3.display_info())