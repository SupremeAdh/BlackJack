import random

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f'{self.rank["rank"]} of {self.suit}'


class Deck:
    def __init__(self):
        self.cards = []
        suits = ["hearts", "spades", "clubs", "diamonds"]
        ranks = [
            {"rank": "A", "value": 11},
            {"rank": "2", "value": 2},
            {"rank": "3", "value": 3},
            {"rank": "4", "value": 4},
            {"rank": "5", "value": 5},
            {"rank": "6", "value": 6},
            {"rank": "7", "value": 7},
            {"rank": "8", "value": 8},
            {"rank": "9", "value": 9},
            {"rank": "10", "value": 10},
            {"rank": "J", "value": 10},
            {"rank": "Q", "value": 10},
            {"rank": "K", "value": 10},
        ]

        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self, number):
        return [self.cards.pop() for _ in range(number)]


class Hand:
    def __init__(self, dealer=False):
        self.cards = []
        self.dealer = dealer

    def add_card(self, cards):
        self.cards.extend(cards)

    def get_value(self):
        value = 0
        aces = 0

        for card in self.cards:
            value += card.rank["value"]
            if card.rank["rank"] == "A":
                aces += 1

        while value > 21 and aces:
            value -= 10
            aces -= 1

        return value

    def is_blackjack(self):
        return len(self.cards) == 2 and self.get_value() == 21

    def display(self, show_all=False):
        print(f'{"Dealer" if self.dealer else "Your"} Hand:')
        for i, card in enumerate(self.cards):
            if i == 0 and self.dealer and not show_all:
                print("Hidden")
            else:
                print(card)
        if not self.dealer:
            print("Value:", self.get_value())
        print()


class Game:
    def play(self):
        games = int(input("How many games do you want to play? "))

        for game in range(1, games + 1):
            deck = Deck()
            deck.shuffle()

            player = Hand()
            dealer = Hand(dealer=True)

            for _ in range(2):
                player.add_card(deck.deal(1))
                dealer.add_card(deck.deal(1))

            print("\n" + "*" * 30)
            print(f"Game {game}")
            print("*" * 30)

            player.display()
            dealer.display()

            
            if player.is_blackjack() or dealer.is_blackjack():
                dealer.display(show_all=True)
                self.check_winner(player, dealer)
                continue

            # Player turn
            while player.get_value() < 21:
                choice = input("Hit or Stand (h/s): ").lower()
                if choice in ["h", "hit"]:
                    player.add_card(deck.deal(1))
                    player.display()
                else:
                    break

            if player.get_value() > 21:
                print("You busted. Dealer wins.")
                continue

            # Dealer turn
            while dealer.get_value() < 17:
                dealer.add_card(deck.deal(1))

            dealer.display(show_all=True)

            self.check_winner(player, dealer)

        print("Thanks for playing!")


    def check_winner(self, player, dealer):
        if player.is_blackjack() and dealer.is_blackjack():
            print("Both have blackjack! Tie.")
        elif player.is_blackjack():
            print("Blackjack! You win!")
        elif dealer.is_blackjack():
            print("Dealer has blackjack. Dealer wins.")
        elif dealer.get_value() > 21:
            print("Dealer busted. You win!")
        elif player.get_value() > dealer.get_value():
            print("You win!")
        elif player.get_value() < dealer.get_value():
            print("Dealer wins.")
        else:
            print("Tie!")


g = Game()
g.play()
