import random

from card import (COLORS, ACTION_VALUES, WILD_VALUES,
                  NumberCard, ActionCard, WildCard)


class Deck:
    def __init__(self):
        self.cards = []          # 뽑을 더미 (맨 끝 = 맨 위)
        self.discard_pile = []   # 버린 더미 (맨 끝 = 중앙 카드)
        self._build()
        self.shuffle()

    def _build(self):
        for color in COLORS:
            self.cards.append(NumberCard(color, 0))
            for n in range(1, 10):
                self.cards.append(NumberCard(color, n))
                self.cards.append(NumberCard(color, n))
            for v in ACTION_VALUES:
                self.cards.append(ActionCard(color, v))
                self.cards.append(ActionCard(color, v))
        for v in WILD_VALUES:
            for _ in range(4):
                self.cards.append(WildCard(v))

    def shuffle(self):
        random.shuffle(self.cards)

    def draw(self):
        if not self.cards:
            self.recycle()
        if not self.cards:
            return None
        return self.cards.pop()

    def discard(self, card):
        self.discard_pile.append(card)

    def top(self):
        return self.discard_pile[-1] if self.discard_pile else None

    def recycle(self):
        if len(self.discard_pile) <= 1:
            return
        center = self.discard_pile.pop()
        self.cards.extend(self.discard_pile)
        self.discard_pile = [center]
        self.shuffle()

    def draw_start_card(self):
        while True:
            card = self.cards.pop()
            if card.kind == "number":
                self.discard_pile.append(card)
                return card
            self.cards.insert(0, card)   # 숫자 아닌 건 맨 아래로
