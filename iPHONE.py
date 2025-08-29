# Parent class
class Smartphone:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def turn_on(self):
        print(f"{self.brand} {self.model} is turning on...")

    def show_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}")


class CameraPhone(Smartphone):
    def __init__(self, brand, model, camera_megapixels):
        self.brand = brand
        self.model = model
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"Taking a photo with {self.camera_megapixels}MP camera")

# Creating an object of the child class
phone2 = CameraPhone("iPhone", "13", 12)

# Using the methods
phone2.show_info()
phone2.turn_on()
phone2.take_photo()
