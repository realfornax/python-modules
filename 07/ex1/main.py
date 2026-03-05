from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from ex1.Deck import Deck


def main() -> None:
    print("\n=== DataDeck Deck Builder ===\n")
    print("Building deck with different card types...")
    deck = Deck()
    dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
    crystal = ArtifactCard("Mana Crystal", 2, "Rare", 3, "+1 mana per turn")
    bolt = SpellCard("Lightning Bolt", 3, "Common", "Deal 3 damage to target")
    deck.add_card(dragon)
    deck.add_card(crystal)
    deck.add_card(bolt)
    print(f"Deck status: {deck.get_deck_status()}\n")
    while deck.cards:
        card = deck.draw_card()
        if isinstance(card, CreatureCard):
            card_type = "Creature"
        elif isinstance(card, SpellCard):
            card_type = "Spell"
        elif isinstance(card, ArtifactCard):
            card_type = "Artifact"
        else:
            card_type = "Unknown"
        print(f"Drew: {card.name} ({card_type})")
        print(f"Player result: {card.play({})}\n")
    print("Polymorphism in action: Same interface, different card behaviors!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
