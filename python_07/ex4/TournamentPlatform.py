from ex4.TournamentCard import TournamentCard


class TournamentPlatform():

    def __init__(self) -> None:
        self.cards = {}
        self.total_matches = 0

    def register_card(self, card: TournamentCard) -> str:
        stats = card.get_tournament_stats()
        card_id = stats['id']
        self.cards[card_id] = card
        return card_id

    def create_match(self, card1_id: str, card2_id: str) -> dict:

        fighter1 = self.cards.get(card1_id)
        fighter2 = self.cards.get(card2_id)

        if not fighter1 or not fighter2:
            return {"error": "One or both cards not found"}

        if fighter1.attack_value >= fighter2.attack_value:
            winner = fighter1
            loser = fighter2
            w_id, l_id = card1_id, card2_id
        else:
            winner = fighter2
            loser = fighter1
            w_id, l_id = card2_id, card1_id

        winner.update_wins(1)
        loser.update_losses(1)
        self.total_matches += 1

        return {
            "winner": w_id,
            "loser": l_id,
            "winner_rating": winner.rating,
            "loser_rating": loser.rating
        }

    def get_leaderboard(self) -> list:

        cards_list = list(self.cards.values())

        def get_rating(card):
            return card.rating

        cards_list.sort(key=get_rating, reverse=True)

        return cards_list

    def generate_tournament_report(self) -> dict:
        total_cards = len(self.cards)

        if total_cards > 0:
            total_rating = sum(card.rating for card in self.cards.values())
            avg_rating = int(total_rating / total_cards)
        else:
            avg_rating = 0

        return {
            "total_cards": total_cards,
            "matches_played": self.total_matches,
            "avg_rating": avg_rating,
            "platform_status": "active"
        }
