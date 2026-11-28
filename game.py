from card import COLORS
from deck import Deck
from player import Player


class UnoGame:
    def __init__(self):
        self.players = [Player("Player 1"), Player("Player 2")]
        self.deck = None
        self.current_color = None
        self.turn = 0
        self.winner = None
        self.awaiting_uno = False
        self._pending_skip = False

    @property
    def top_card(self):
        if self.deck is None:
            return None
        return self.deck.top()

    def current_player(self):
        return self.players[self.turn]

    def other_player(self):
        return self.players[1 - self.turn]

    def start(self):
        self.deck = Deck()
        self.turn = 0
        self.winner = None
        self.awaiting_uno = False
        self._pending_skip = False

        for player in self.players:
            player.hand.clear()
            player.uno_declared = False

        for _ in range(5):
            for player in self.players:
                self._give(player, 1)

        start_card = self.deck.draw_start_card()
        self.current_color = start_card.color

        return True, f"게임 시작! 시작 카드: {start_card}"

    def play(self, index, chosen_color=None):
        if self.winner is not None:
            return False, "이미 게임이 끝났습니다."

        if self.awaiting_uno:
            return False, "UNO 선언 또는 턴 넘기기를 먼저 해야 합니다."

        player = self.current_player()

        if not isinstance(index, int) or index < 0 or index >= len(player.hand):
            return False, "잘못된 카드 번호입니다."

        card = player.hand[index]

        if not card.is_playable_on(self.top_card, self.current_color):
            return False, "낼 수 없는 카드입니다."

        if card.is_wild() and chosen_color not in COLORS:
            return False, "색을 골라야 합니다."

        played_card = player.play_card(index)
        self.deck.discard(played_card)

        if played_card.is_wild():
            self.current_color = chosen_color
        else:
            self.current_color = played_card.color

        if player.has_won():
            self.winner = player
            return True, f"{player.name} 승리!"

        skip, message = self.apply_effect(played_card)

        if len(player.hand) == 1:
            self.awaiting_uno = True
            self._pending_skip = skip
            return True, f"{message} 1장 남음! UNO를 선언하거나 턴을 넘기세요."

        self.next_turn(skip)
        return True, message

    def apply_effect(self, card):
        other = self.other_player()

        if card.value in ("skip", "reverse"):
            return True, f"{card} → 상대 차례를 건너뜁니다."

        if card.value == "draw2":
            self._give(other, 2)
            return True, f"{other.name}이(가) 카드 2장을 뽑습니다."

        if card.value == "wild4":
            self._give(other, 4)
            return True, f"{other.name}이(가) 카드 4장을 뽑습니다. 색: {self.current_color}"

        if card.value == "wild":
            return False, f"색을 {self.current_color}(으)로 바꿨습니다."
        return False, f"{card}을(를) 냈습니다."

    def draw_card(self):
        if self.winner is not None:
            return False, "이미 게임이 끝났습니다."

        if self.awaiting_uno:
            return False, "UNO 선언 또는 턴 넘기기를 먼저 해야 합니다."

        player = self.current_player()
        drawn_card = self.deck.draw()

        if drawn_card is None:
            return False, "뽑을 수 있는 카드가 없습니다."

        player.receive_card(drawn_card)
        self.next_turn(False)
        return True, f"{player.name}이(가) 카드 1장을 뽑았습니다."

    def declare_uno(self):
        if not self.awaiting_uno:
            return False, "지금은 UNO를 선언할 수 없습니다."

        player = self.current_player()
        player.declare_uno()
        self._finish_turn()
        return True, f"{player.name}: UNO!"

    def pass_turn(self):
        if not self.awaiting_uno:
            return False, "지금은 턴을 넘길 수 없습니다."

        player = self.current_player()
        self._give(player, 2)
        self._finish_turn()
        return True, f"{player.name}: UNO 미선언 벌칙으로 카드 2장을 뽑았습니다."

    def next_turn(self, skip):
        if not skip:
            self.turn = 1 - self.turn

    def _finish_turn(self):
        self.awaiting_uno = False
        pending_skip = self._pending_skip
        self._pending_skip = False
        self.next_turn(pending_skip)

    def _give(self, player, n):
        for _ in range(n):
            player.receive_card(self.deck.draw())

    def get_winner(self):
        return self.winner
