class Superhero:
    """A class representing a superhero with unique abilities."""
    
    # Class attribute to track total number of superheroes
    total_heroes = 0
    
    def __init__(self, name, secret_identity, powers, strength_level, is_alive=True):
        """
        Initialize a Superhero instance.
        
        Args:
            name (str): The hero's public name
            secret_identity (str): The hero's secret identity
            powers (list): List of superpowers
            strength_level (int): Power level from 1-100
            is_alive (bool): Whether the hero is alive (default: True)
        """
        self.name = name
        self._secret_identity = secret_identity  # Encapsulated attribute
        self.powers = powers
        self.strength_level = strength_level
        self.is_alive = is_alive
        self._mission_success_count = 0  # Private attribute
        
        Superhero.total_heroes += 1
    
    def use_power(self, power_index):
        """Use a specific power from the hero's power list."""
        if not self.is_alive:
            print(f"{self.name} can't use powers - they're no longer with us! 💀")
            return
        
        if power_index < len(self.powers):
            power = self.powers[power_index]
            print(f"{self.name} uses {power}! 💥")
            # Using powers drains strength
            self.strength_level -= 5
            if self.strength_level < 0:
                self.strength_level = 0
                print(f"{self.name} is exhausted!")
        else:
            print(f"{self.name} doesn't have that power!")
    
    def complete_mission(self, difficulty):
        """Complete a mission with given difficulty level."""
        if not self.is_alive:
            print(f"{self.name} can't complete missions - they're deceased! ⚰️")
            return False
        
        success = self.strength_level >= difficulty
        if success:
            print(f"{self.name} successfully completed the mission! 🎉")
            self._mission_success_count += 1
            # Gain experience from successful missions
            self.strength_level += 2
            if self.strength_level > 100:
                self.strength_level = 100
        else:
            print(f"{self.name} failed the mission! 😞")
            # Small chance of death for failed difficult missions
            if difficulty > 80 and random.random() < 0.3:
                self.is_alive = False
                print(f"Tragically, {self.name} perished in the attempt! 💀")
        
        return success
    
    def reveal_secret_identity(self):
        """Reveal the hero's secret identity."""
        return f"{self.name}'s secret identity is {self._secret_identity}!"
    
    def get_mission_count(self):
        """Get the number of successful missions (encapsulated data access)."""
        return self._mission_success_count
    
    def __str__(self):
        """String representation of the superhero."""
        status = "Alive" if self.is_alive else "Deceased"
        return (f"{self.name} (Strength: {self.strength_level}, "
                f"Powers: {len(self.powers)}, Status: {status})")
    
    @classmethod
    def get_total_heroes(cls):
        """Get the total number of superheroes created."""
        return cls.total_heroes


# Inheritance example: A specific type of superhero
class TechHero(Superhero):
    """A superhero who relies on technology and gadgets."""
    
    def __init__(self, name, secret_identity, powers, strength_level, gadgets, is_alive=True):
        """
        Initialize a TechHero instance.
        
        Args:
            gadgets (list): List of technological gadgets
            Other parameters same as Superhero
        """
        super().__init__(name, secret_identity, powers, strength_level, is_alive)
        self.gadgets = gadgets
        self._battery_level = 100  # Private attribute specific to TechHero
    
    def use_gadget(self, gadget_index):
        """Use a specific gadget from the hero's gadget list."""
        if self._battery_level <= 0:
            print("Battery depleted! Cannot use gadgets. 🔋")
            return False
        
        if gadget_index < len(self.gadgets):
            gadget = self.gadgets[gadget_index]
            print(f"{self.name} uses {gadget}! 🤖")
            self._battery_level -= 15
            return True
        else:
            print(f"{self.name} doesn't have that gadget!")
            return False
    
    def recharge(self):
        """Recharge the hero's gadgets."""
        print(f"{self.name} is recharging... ⚡")
        self._battery_level = 100
        print("Battery fully charged! 🔋")
    
    # Overriding the parent class method
    def use_power(self, power_index):
        """Use a specific power with tech-enhanced efficiency."""
        if not self.is_alive:
            print(f"{self.name} can't use powers - they're no longer with us! 💀")
            return
        
        if power_index < len(self.powers):
            power = self.powers[power_index]
            print(f"{self.name} uses {power} with technological enhancement! 🔧💥")
            # Tech heroes lose less strength when using powers
            self.strength_level -= 2
            if self.strength_level < 0:
                self.strength_level = 0
                print(f"{self.name} is exhausted!")
        else:
            print(f"{self.name} doesn't have that power!")
    
    def __str__(self):
        """String representation of the tech hero."""
        base_info = super().__str__()
        return f"{base_info} (Gadgets: {len(self.gadgets)}, Battery: {self._battery_level}%)"


# Demonstration
if __name__ == "__main__":
    import random
    
    # Create regular superheroes
    superman = Superhero("Superman", "Clark Kent", 
                        ["Flight", "Super Strength", "Heat Vision", "X-Ray Vision"], 
                        95)
    
    batman = TechHero("Batman", "Bruce Wayne",
                     ["Martial Arts", "Detective Skills", "Stealth"],
                     85, ["Batarang", "Grappling Hook", "Batmobile", "Smoke Pellets"])
    
    # Demonstrate functionality
    print("=== SUPERHERO DEMONSTRATION ===")
    print(superman)
    print(batman)
    print()
    
    print("=== USING POWERS ===")
    superman.use_power(0)  # Flight
    superman.use_power(2)  # Heat Vision
    batman.use_power(0)    # Martial Arts (tech-enhanced)
    print()
    
    print("=== USING GADGETS ===")
    batman.use_gadget(0)   # Batarang
    batman.use_gadget(2)   # Batmobile
    print()
    
    print("=== COMPLETING MISSIONS ===")
    superman.complete_mission(70)
    batman.complete_mission(80)
    print()
    
    print("=== SECRET IDENTITIES ===")
    print(superman.reveal_secret_identity())
    print(batman.reveal_secret_identity())
    print()
    
    print("=== MISSION COUNTS ===")
    print(f"{superman.name} has completed {superman.get_mission_count()} missions")
    print(f"{batman.name} has completed {batman.get_mission_count()} missions")
    print()
    
    print("=== RECHARGING ===")
    batman.recharge()
    print()
    
    print("=== TOTAL HEROES ===")
    print(f"Total superheroes created: {Superhero.get_total_heroes()}")
    
    
    
    
    
    
    
# assignment 2


class Vehicle:
    """Base class for all vehicles"""
    
    def __init__(self, name, max_speed):
        self.name = name
        self.max_speed = max_speed
    
    def move(self):
        """Base move method to be overridden by subclasses"""
        raise NotImplementedError("Subclasses must implement move()")
    
    def __str__(self):
        return f"{self.name} (Max speed: {self.max_speed} km/h)"


class Car(Vehicle):
    """A car vehicle that drives on roads"""
    
    def __init__(self, name, max_speed, fuel_type):
        super().__init__(name, max_speed)
        self.fuel_type = fuel_type
    
    def move(self):
        return f"{self.name} is driving on the road 🚗"
    
    def honk(self):
        return "Beep beep! 🚗"
    
    def __str__(self):
        return f"{super().__str__()} - Fuel: {self.fuel_type}"


class Airplane(Vehicle):
    """An airplane that flies in the sky"""
    
    def __init__(self, name, max_speed, wingspan):
        super().__init__(name, max_speed)
        self.wingspan = wingspan  # in meters
    
    def move(self):
        return f"{self.name} is flying in the sky ✈️"
    
    def take_off(self):
        return f"{self.name} is taking off! 🛫"
    
    def __str__(self):
        return f"{super().__str__()} - Wingspan: {self.wingspan}m"


class Boat(Vehicle):
    """A boat that sails on water"""
    
    def __init__(self, name, max_speed, displacement):
        super().__init__(name, max_speed)
        self.displacement = displacement  # in tons
    
    def move(self):
        return f"{self.name} is sailing on water 🚢"
    
    def anchor(self):
        return f"{self.name} is dropping anchor! ⚓"
    
    def __str__(self):
        return f"{super().__str__()} - Displacement: {self.displacement}t"


class Bicycle(Vehicle):
    """A bicycle that is pedaled on paths"""
    
    def __init__(self, name, max_speed, gear_count):
        super().__init__(name, max_speed)
        self.gear_count = gear_count
    
    def move(self):
        return f"{self.name} is being pedaled on the path 🚴"
    
    def ring_bell(self):
        return "Ring ring! 🔔"
    
    def __str__(self):
        return f"{super().__str__()} - Gears: {self.gear_count}"


class Rocket(Vehicle):
    """A rocket that launches into space"""
    
    def __init__(self, name, max_speed, stages):
        super().__init__(name, max_speed)
        self.stages = stages
    
    def move(self):
        return f"{self.name} is launching into space! 🚀"
    
    def stage_separation(self):
        return "Stage separation complete! 🛰️"
    
    def __str__(self):
        return f"{super().__str__()} - Stages: {self.stages}"


# Demonstration function
def demonstrate_movement(vehicles):
    """Demonstrate polymorphism by calling move() on different vehicles"""
    print("=== VEHICLE MOVEMENT DEMONSTRATION ===")
    for vehicle in vehicles:
        print(vehicle)
        print(vehicle.move())
        
        # Demonstrate some unique methods
        if isinstance(vehicle, Car):
            print(vehicle.honk())
        elif isinstance(vehicle, Airplane):
            print(vehicle.take_off())
        elif isinstance(vehicle, Boat):
            print(vehicle.anchor())
        elif isinstance(vehicle, Bicycle):
            print(vehicle.ring_bell())
        elif isinstance(vehicle, Rocket):
            print(vehicle.stage_separation())
        
        print()  # Empty line for readability


# Create a list of different vehicles
if __name__ == "__main__":
    vehicles = [
        Car("Toyota Camry", 180, "Gasoline"),
        Airplane("Boeing 747", 920, 68.5),
        Boat("Queen Mary 2", 56, 76,000),
        Bicycle("Mountain Bike", 40, 21),
        Rocket("Falcon 9", 27,000, 2)
    ]
    
    # Demonstrate polymorphic behavior
    demonstrate_movement(vehicles)
    
    # Additional demonstration: just the move() methods
    print("=== JUST THE MOVE METHODS ===")
    for vehicle in vehicles:
        print(vehicle.move())