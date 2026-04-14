# 1. Mixins - დამატებითი ფუნქციონალი
class WiFiMixin:
    def connect_to_internet(self):
        print(f"{self.model} წარმატებით დაუკავშირდა WiFi ქსელს.")

class BatteryMixin:
    def __init__(self, battery_level=100):
        self.battery_level = battery_level

    def show_battery(self):
        print(f"ელემენტის მუხტი: {self.battery_level}%")

# 2. ბაზისური კლასი
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.is_on = False

    def toggle_power(self):
        self.is_on = not self.is_on
        status = "ჩართულია" if self.is_on else "გამორთულია"
        print(f"{self.brand} {self.model} {status}.")

# 3. შვილობილი კლასები სხვადასხვა მემკვიდრეობითობით

class SmartLight(Device, WiFiMixin):
    """Multiple Inheritance: Device + WiFi"""
    def __init__(self, brand, model, brightness=50):
        super().__init__(brand, model)
        self.brightness = brightness

    def set_brightness(self, level):
        self.brightness = level
        print(f"სიკაშკაშე დაყენდა {self.brightness}%-ზე.")

class SmartSpeaker(Device, WiFiMixin, BatteryMixin):
    """Multiple Inheritance: Device + WiFi + Battery"""
    def __init__(self, brand, model, battery_level=100):
        # ვინაიდან რამდენიმე მშობელი გვყავს, ვიყენებთ პირდაპირ ინიციალიზაციას
        Device.__init__(self, brand, model)
        BatteryMixin.__init__(self, battery_level)

    def toggle_power(self):
        """Method Overriding (ბონუს დავალება)"""
        super().toggle_power()
        if self.is_on:
            print("Hello! I am ready.")

    def play_music(self, song):
        if self.is_on:
            print(f"ახლა უკრავს: {song}")
        else:
            print("გთხოვთ, ჯერ ჩართოთ სპიკერი.")

class DigitalThermostat(Device):
    """Single Inheritance: მხოლოდ Device"""
    def __init__(self, brand, model, temperature=22):
        super().__init__(brand, model)
        self.temperature = temperature

    def set_temp(self, new_temp):
        self.temperature = new_temp
        print(f"ტემპერატურა შეიცვალა: {self.temperature}°C")

# --- ტესტირება ---

print("--- Smart Light ---")
bulb = SmartLight("Philips", "Hue Gen 2")
bulb.toggle_power()
bulb.connect_to_internet()

print("\n--- Smart Speaker ---")
speaker = SmartSpeaker("JBL", "Flip 6", 85)
speaker.toggle_power() # აქ გამოჩნდება ბონუს ტექსტი
speaker.show_battery()
speaker.play_music("Yesterday - The Beatles")

print("\n--- Thermostat ---")
ac = DigitalThermostat("Nest", "Learning T3")
ac.set_temp(24)
# ac.connect_to_internet() # ეს ხაზი შეცდომას ამოაგდებს, რადგან თერმოსტატს WiFi არ აქვს