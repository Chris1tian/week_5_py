# Smartphone class
class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.__battery_life = battery_life   # private attribute (encapsulation)

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def browse_internet(self):
        print(f"{self.brand} {self.model} is browsing the internet 🌐")

    def battery_status(self):
        print(f"Battery life remaining: {self.__battery_life}% 🔋")


# Inherited class
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery_life, gpu):
        super().__init__(brand, model, battery_life)
        self.gpu = gpu

    # Polymorphism: redefine browse_internet()
    def browse_internet(self):
        print(f"{self.brand} {self.model} (Gaming Edition) is browsing with turbo speed 🚀")

    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} 🎮")


# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S22", 85)
gaming_phone1 = GamingPhone("Asus", "ROG Phone 6", 95, "Adreno 730")

# Using methods
phone1.make_call("0712345678")
phone1.browse_internet()
phone1.battery_status()

print("\n--- Gaming Phone ---")
gaming_phone1.make_call("0798765432")
gaming_phone1.browse_internet()   # polymorphic behavior
gaming_phone1.play_game("Call of Duty")
gaming_phone1.battery_status()
