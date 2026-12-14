class Inventory:
    def __init__(self, quantity=0):
        self.quantity = quantity

    def add(self, amount):
        self.quantity += amount


if __name__ == "__main__":
    inv = Inventory(10)
    print("Початкова кількість:", inv.quantity)
    inv.add(5)
    print("Кількість після add(5):", inv.quantity)
