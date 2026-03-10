from ex0.Card import Card
from ex3.CardFactory import CardFactory
from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard


class FantasyCardFactory (CardFactory):

    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        new_creature = CreatureCard(name_or_power, 5, "epic", 5, 10)
        return new_creature

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        new_spell = SpellCard(name_or_power, 3, "epic", "Burn the enemy")
        return new_spell

    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        ne_artifact = ArtifactCard(name_or_power, 3, "rare", 4, "allow to fly")
        return ne_artifact

    def create_themed_deck(self, size: int) -> dict:
        deck = []
        for i in range(size):
            cycle = i % 4

            if cycle == 0:
                deck.append(self.create_creature("Fire dragon"))
            elif cycle == 1:
                deck.append(self.create_creature("Goblin Warrior"))
            elif cycle == 2:
                deck.append(self.create_spell("Lightning Bolt"))
            else:
                deck.append(self.create_artifact("mana_ring"))

        return {
            "deck_name": "Fantasy Legion",
            "cards": deck
        }

    def get_supported_types(self) -> dict:
        return {
            "creatures": ['dragon', 'goblin'],
            "spells": ['fireball'],
            "artifacts": ['mana_ring']
        }
