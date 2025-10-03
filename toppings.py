class Topping:
    def __init__(self, topping_type: str, weight: float):
        self.topping_type = topping_type
        self.weight = weight

    # Getters
    def get_topping_type(self):
        return self.__topping_type

    def get_weight(self):
        return self.__weight

    # Setters
    def set_topping_type(self, topping_type):
        self.__topping_type = topping_type

    def set_weight(self, weight):
        if weight <= 0:
            raise ValueError("Weight must be positive")
        self.__weight = weight

    # Properties
    topping_type = property(get_topping_type, set_topping_type)
    weight = property(get_weight, set_weight)
