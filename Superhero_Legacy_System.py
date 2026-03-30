class Hero:
    def __init__(self, name):
        self.name = name
        self.energy = 100

    def introduce(self):
        print(f"I am {self.name}. Energy Level: {self.energy}%")

# Hierarchical: Both SpeedHero and StrengthHero inherit from Hero
class SpeedHero(Hero):
    def run_fast(self):
        print(f"⚡ {self.name} is running at the speed of light!")

class StrengthHero(Hero):
    def super_punch(self):
        print(f"{self.name} smashed through a brick wall!")

class FlyingHero(Hero):
    def fly(self):
        print(f"{self.name} is soaring through the clouds!")

class SpaceGuardian(FlyingHero): # Hero -> FlyingHero -> SpaceGuardian
    def travel_to_mars(self):
        print(f"{self.name} has left Earth's atmosphere for Mars!")

class BasePower(Hero):
    def activate(self):
        print(f"Initializing {self.name}'s core systems...")

class Scientist(BasePower):
    def activate(self):
        super().activate()
        print("High-tech gadgets online!")

class Sorcerer(BasePower):
    def activate(self):
        super().activate()
        print("Ancient magic aura activated!")

# Multiple Inheritance - The Diamond Structure
class HybridSuperHero(Scientist, Sorcerer):
    def activate(self):
        print(f"--- {self.name} is transforming! ---")
        super().activate() # This triggers the MRO chain

if __name__ == "__main__":
    print("--- 1. Hierarchical Branch ---")
    flash = SpeedHero("The Flash")
    flash.introduce()
    flash.run_fast()

    print("\n--- 2. Multi-level Branch ---")
    guardian = SpaceGuardian("Star-Lord")
    guardian.fly()           # Inherited from FlyingHero
    guardian.travel_to_mars() # Specific to SpaceGuardian

    print("\n--- 3. The Diamond Hybrid ---")
    # This hero combines Science and Magic!
    ultra_hero = HybridSuperHero("Techno-Mage")
    ultra_hero.activate() 
    
    print("\n--- How Python searches for powers (MRO) ---")
    # This shows the exact order Python follows to find methods
    for index, cls in enumerate(HybridSuperHero.mro()):
        print(f"{index + 1}. {cls.__name__}")
  