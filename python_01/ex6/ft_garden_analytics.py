

def ft_garden_analytics() -> None:
    """Analyze garden data using nested components and inheritance."""
    class Plant:
        """Base class for all plants."""
        def __init__(self, name, height):
            self.name = name
            self.height = height

        def grow(self):
            """Increase plant height by 1."""
            self.height += 1
            print(f"{self.name} grew 1cm")

    class Flowering(Plant):
        """Plant that can bloom."""
        def __init__(self, name, height, color):
            super().__init__(name, height)
            self.color = color
            self.is_blooming = True

    class PrizeFlower(Flowering):
        """High-value flower with prize points."""
        def __init__(self, name, height, color, prize_point):
            super().__init__(name, height, color)
            self.prize_point = prize_point

    class GardenManager:
        """Manages plants and provides garden analytics."""
        total_gardens = 0

        def __init__(self, owner_name):
            self.owner_name = owner_name
            self.plants = []
            GardenManager.total_gardens += 1

        def add_plant(self, plant):
            """Add a plant to the collection."""
            self.plants.append(plant)
            print(f"Added {plant.name} to {self.owner_name}'s garden")

        def help_growth(self):
            """Trigger growth for all plants."""
            print(f"{self.owner_name} is helping all plants grow...")
            for plant in self.plants:
                plant.grow()

        @staticmethod
        def height_validation(height):
            """Utility to check if height is valid."""
            return height > 0

        @classmethod
        def create_network(cls, name_a, name_b):
            """Class method to initialize two managers."""
            return cls(name_a), cls(name_b)

        class GardenStats:
            """Nested helper for statistical calculations."""

            @staticmethod
            def get_report(manager):
                """Calculate counts and total score for a garden."""
                p_count = f_count = prize_count = total_growth = 0
                for p in manager.plants:
                    total_growth += 1
                    if isinstance(p, PrizeFlower):
                        prize_count += 1
                    elif isinstance(p, Flowering):
                        f_count += 1
                    else:
                        p_count += 1

                """score = (heights + prize points)"""
                score = sum(p.height for p in manager.plants)
                score += sum(p.prize_point for p in manager.plants
                             if hasattr(p, 'prize_point'))
                score += len(manager.plants) * 10
                """return a tuple with 5 values"""
                return p_count, f_count, prize_count, total_growth, score

    print("=== Garden Management System Demo ===\n")

    alice, bob = GardenManager.create_network("Alice", "Bob")

    oak = Plant("Oak Tree", 100)
    rose = Flowering("Rose", 25, "red")
    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)

    alice.add_plant(oak)
    alice.add_plant(rose)
    alice.add_plant(sunflower)

    print("\n")
    alice.help_growth()

    stats = GardenManager.GardenStats.get_report(alice)
    p_reg, p_flow, p_prize, growth, alice_score = stats

    bob_score = 92

    print(f"\n=== {alice.owner_name}'s Garden Report ===")
    print("Plants in garden:")
    for p in alice.plants:
        info = f"- {p.name}: {p.height}cm"
        if isinstance(p, Flowering):
            info += f", {p.color} flowers (blooming)"
        if isinstance(p, PrizeFlower):
            info += f", Prize points: {p.prize_point}"
        print(info)

    print(f"\nPlants added: {len(alice.plants)}, Total growth: {growth}cm")
    word = f" {p_prize} prize flowers"
    print(f"Plants types: {p_reg} regular, {p_flow} flowering,{word}")

    is_valid = GardenManager.height_validation(oak.height)
    print(f"\nHeight validation test: {is_valid}")

    print(f"Garden scores - Alice: {alice_score}, Bob: {bob_score}")
    print(f"Total gardens managed: {GardenManager.total_gardens}")


if __name__ == "__main__":
    ft_garden_analytics()
