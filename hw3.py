import random

class Product:
    def __init__(self, name):
        self.name = name
        self.price = random.randint(1, 10000)

    def show_info(self):
        print("Назва:", self.name)
        print("Ціна:", self.price, "грн")


while True:
    name = input("\nВведіть назву товару: ")

    if name == "exit":
        break

    if len(name.replace(" ", "")) > 30:
        print("Назва занадто довга!")
        continue

    if random.randint(1, 5) == 1:
        print("Товар не знайдено!")
    else:
        print("Товар знайдено!")
        product = Product(name)
        product.show_info()
