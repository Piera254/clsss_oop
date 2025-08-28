# Base Class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.__brand = brand      # private (encapsulation)
        self.__model = model
        self.__storage = storage

    # Getter (to access private attributes)
    def get_brand(self):
        return self.__brand
    
    def get_model(self):
        return self.__model

    # Method
    def call(self, number):
        return f"Calling {number} from {self.__brand} {self.__model}..."
    
    def details(self):
        return f"{self.__brand} {self.__model} with {self.__storage}GB storage"


    # Derived Class (Inheritance)
class SmartphoneWithCamera(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        # Call parent constructor
        super().__init__(brand, model, storage)
        self.__camera_megapixels = camera_megapixels

    # New method
    def take_photo(self):
        return f"Taking a photo with {self.__camera_megapixels}MP camera!"

    # Polymorphism: overriding details method
    def details(self):
        return super().details() + f" and a {self.__camera_megapixels}MP camera"

# Objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256)
phone2 = SmartphoneWithCamera("Apple", "iPhone 14", 512, 48)


print(phone1.details())       # Encapsulation in action
print(phone1.call("0723456789"))

print(phone2.details())       # Polymorphism 
print(phone2.take_photo())


