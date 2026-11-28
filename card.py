COLORS = ["red", "yellow", "green", "blue"]
ACTION_VALUES = ["skip", "reverse", "draw2"]
WILD_VALUES = ["wild", "wild4"]


class Card:
    def __init__(self, color, value, kind):
        self.color = color    # "red" "yellow" "green" "blue" / Wild는 None
        self.value = value    # 0~9, "skip", "reverse", "draw2", "wild", "wild4"
        self.kind = kind      # "number", "action", "wild"

    def is_wild(self):
        return self.kind == "wild"

    def is_playable_on(self, top_card, current_color):
        if self.is_wild():
            return True
        if self.color == current_color:      # top_card.color 아님 (Wild 위에서 고른 색 때문)
            return True
        if self.value == top_card.value:
            return True
        return False

    def __str__(self):
        return f"{self.color} {self.value}" if self.color else f"wild {self.value}"

    __repr__ = __str__


class NumberCard(Card):
    def __init__(self, color, value):
        super().__init__(color, value, "number")


class ActionCard(Card):
    def __init__(self, color, value):
        super().__init__(color, value, "action")


class WildCard(Card):
    def __init__(self, value):
        super().__init__(None, value, "wild")
