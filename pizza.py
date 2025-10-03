class Pizza:
    def __init__(self, name: str, dough, toppings_capacity: int):
        self.name = name
        self.dough = dough
        self.toppings_capacity = toppings_capacity
        self.toppings = {}

    # Getters
    def get_name(self):
        return self.__name

    def get_dough(self):
        return self.__dough

    def get_toppings(self):
        return self.__toppings

    def get_toppings_capacity(self):
        return self.__toppings_capacity

    # Setters
    def set_name(self, name):
        self.__name = name

    def set_dough(self, dough):
        self.__dough = dough

    def set_toppings_capacity(self, toppings_capacity):
        self.__toppings_capacity = toppings_capacity

    # Properties
    name = property(get_name, set_name)
    dough = property(get_dough, set_dough)
    toppings = property(get_toppings)
    toppings_capacity = property(get_toppings_capacity, set_toppings_capacity)

    # Methods
    def add_topping(self, topping):
        if len(self.toppings) >= self.toppings_capacity and topping.topping_type not in self.toppings:
            raise ValueError("Not enough space for another topping")

        if topping.topping_type in self.toppings:
            self.toppings[topping.topping_type] += topping.weight
        else:
            self.toppings[topping.topping_type] = topping.weight

    def calculate_total_weight(self):
        return self.dough.weight + sum(self.toppings.values())
