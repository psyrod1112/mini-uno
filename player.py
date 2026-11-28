class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.uno_declared = False

    def receive_card(self, card):
        if card is None:
            return

        self.hand.append(card)

        if len(self.hand) >= 2:
            self.uno_declared = False

    def play_card(self, index):
        return self.hand.pop(index)

    def declare_uno(self):
        self.uno_declared = True

    def has_won(self):
        return len(self.hand) == 0

    def playable_indices(self, top_card, current_color):
        playable = []
        for index, card in enumerate(self.hand):
            if card.is_playable_on(top_card, current_color):
                playable.append(index)
        return playable

    def __len__(self):
        return len(self.hand)

    def __str__(self):
        return f"{self.name} ({len(self.hand)}장)"
