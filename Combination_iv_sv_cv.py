class Bakery:
    shop_name = "Sweet Crumbs"  
    
    def __init__(self, order_id, item, quantity):
        self.order_id = order_id
        self.item = item
        self.quantity = quantity
    
    # Instance Method
    def order_details(self):
        return f"Order {self.order_id}: {self.quantity} x {self.item} from {Bakery.shop_name}"
    
    # Class Method
    @classmethod
    def change_shop_name(cls, new_name):
        cls.shop_name = new_name
        return f"Shop name updated to {cls.shop_name}"
    
    # Static Method
    @staticmethod
    def is_valid_quantity(qty):
        return qty > 0


# Using instance method
order1 = Bakery(101, "Chocolate Cake", 2)
print(order1.order_details())

# Using static method
print(Bakery.is_valid_quantity(3))  # True
print(order1.is_valid_quantity(0))  # False

# Using class method
print(Bakery.change_shop_name("Cake Palace"))
print(order1.order_details())  # See updated shop name
