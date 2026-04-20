class Device:
    def __init__(self, name, price, stock, warranty):
        self.name = name
        self.price = price
        self.stock = stock
        self.warranty = warranty

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Price: {self.price}")
        print(f"Stock: {self.stock}")
        print(f"Warranty: {self.warranty} months")

    def apply_discount(self, discount_percentage):
        discounted_price = self.price - (self.price * discount_percentage / 100)
        print(f"Discounted price: {discounted_price}")
        return discounted_price

    def is_available(self, amount):
        return self.stock >= amount

    def reduce_stock(self, amount):
        if self.stock >= amount:
            self.stock -= amount
        else:
            print("Not enough stock")


class Smartphone(Device):
    def __init__(self, name, price, stock, warranty, screen_size, battery_life):
        super().__init__(name, price, stock, warranty)
        self.screen_size = screen_size
        self.battery_life = battery_life

    def __str__(self):
        return (f"Smartphone: {self.name}, Price: {self.price}, Stock: {self.stock}, "
                f"Warranty: {self.warranty} months, Screen Size: {self.screen_size}, "
                f"Battery Life: {self.battery_life}h")

    def make_call(self):
        print("Making call...")

    def install_app(self):
        print("Installing app...")


class Laptop(Device):
    def __init__(self, name, price, stock, warranty, ram_size, processor_speed):
        super().__init__(name, price, stock, warranty)
        self.ram_size = ram_size
        self.processor_speed = processor_speed

    def __str__(self):
        return (f"Laptop: {self.name}, Price: {self.price}, Stock: {self.stock}, "
                f"Warranty: {self.warranty} months, RAM: {self.ram_size}GB, "
                f"Processor Speed: {self.processor_speed}GHz")

    def run_program(self):
        print("Running program...")

    def use_keyboard(self):
        print("Typing...")


class Tablet(Device):
    def __init__(self, name, price, stock, warranty, screen_resolution, weight):
        super().__init__(name, price, stock, warranty)
        self.screen_resolution = screen_resolution
        self.weight = weight

    def __str__(self):
        return (f"Tablet: {self.name}, Price: {self.price}, Stock: {self.stock}, "
                f"Warranty: {self.warranty} months, Resolution: {self.screen_resolution}, "
                f"Weight: {self.weight}kg")

    def browse_internet(self):
        print("Browsing internet...")

    def use_touchscreen(self):
        print("Using touchscreen...")


class CartClass:
    def __init__(self):
        self.items = []
        self.total_price = 0

    def add_device(self, device, amount):
        if device.is_available(amount):
            self.items.append((device, amount))
            self.total_price += device.price * amount
            device.reduce_stock(amount)
            print(f"Added {amount} x {device.name} to cart")
        else:
            print(f"Not enough stock for {device.name}")

    def show_cart(self):
        print("\n--- CART ---")
        if not self.items:
            print("Cart is empty")
            return

        for device, amount in self.items:
            print(f"{device.name} x {amount} = {device.price * amount}")
        print(f"Total price: {self.total_price}")


def main():
    phone = Smartphone("iPhone 15", 1200, 5, 12, 6.1, 20)
    laptop = Laptop("MacBook Air", 1500, 3, 24, 16, 3.2)
    tablet = Tablet("iPad Pro", 900, 4, 12, "2732x2048", 0.47)

    cart = CartClass()

    while True:
        print("\n===== MENU =====")
        print("1. Show all devices")
        print("2. Add smartphone to cart")
        print("3. Add laptop to cart")
        print("4. Add tablet to cart")
        print("5. Show cart")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("\n--- DEVICES ---")
            print(phone)
            print(laptop)
            print(tablet)

        elif choice == "2":
            amount = int(input("How many smartphones? "))
            cart.add_device(phone, amount)

        elif choice == "3":
            amount = int(input("How many laptops? "))
            cart.add_device(laptop, amount)

        elif choice == "4":
            amount = int(input("How many tablets? "))
            cart.add_device(tablet, amount)

        elif choice == "5":
            cart.show_cart()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option")


main()