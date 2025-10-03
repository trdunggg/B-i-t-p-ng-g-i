class Dough:
    def __init__(self, flour_type: str, baking_technique: str, weight: float):
        self.flour_type = flour_type
        self.baking_technique = baking_technique
        self.weight = weight

    # Getters
    def get_flour_type(self):
        return self.__flour_type

    def get_baking_technique(self):
        return self.__baking_technique

    def get_weight(self):
        return self.__weight

    # Setters
    def set_flour_type(self, flour_type):
        self.__flour_type = flour_type

    def set_baking_technique(self, baking_technique):
        self.__baking_technique = baking_technique

    def set_weight(self, weight):
        if weight <= 0:
            raise ValueError("Weight must be positive")
        self.__weight = weight

    # Properties
    flour_type = property(get_flour_type, set_flour_type)
    baking_technique = property(get_baking_technique, set_baking_technique)
    weight = property(get_weight, set_weight)
