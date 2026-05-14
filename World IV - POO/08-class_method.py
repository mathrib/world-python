class Console:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @classmethod          # ← deve estar indentado dentro da classe
    def from_text(cls, string):
        import re
        items = re.findall(r"é (\w+)", string)
        name = items[0]
        price = items[1]
        return cls(name, int(price))

wiiu = Console.from_text("o nome é Wiiu e o preço é 1000")
print(wiiu.name, wiiu.price)  # Wiiu 1000