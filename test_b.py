from card import NumberCard, ActionCard, WildCard
from game import UnoGame


def setup(hand, top, color):
    g = UnoGame()
    g.start()
    g.current_player().hand = hand
    g.deck.discard(top)
    g.current_color = color
    return g


ok, msg = UnoGame().start()
assert ok is True and isinstance(msg, str)

g = setup([ActionCard("red", "draw2"), NumberCard("blue", 1), NumberCard("blue", 2)], NumberCard("red", 7), "red")
before = len(g.other_player().hand)
assert g.play(0)[0] and len(g.other_player().hand) == before + 2 and g.turn == 0

g = setup([WildCard("wild4"), NumberCard("blue", 1), NumberCard("blue", 2)], NumberCard("red", 7), "red")
before = len(g.other_player().hand)
assert g.play(0) == (False, "색을 골라야 합니다.")
assert g.play(0, "green")[0] and len(g.other_player().hand) == before + 4
assert g.current_color == "green" and g.turn == 0

for value in ["skip", "reverse"]:
    g = setup([ActionCard("red", value), NumberCard("blue", 1), NumberCard("blue", 2)], NumberCard("red", 7), "red")
    g.play(0)
    assert g.turn == 0, value
g = setup([NumberCard("red", 1), NumberCard("blue", 1), NumberCard("blue", 2)], NumberCard("red", 7), "red")
g.play(0)
assert g.turn == 1

g = setup([NumberCard("blue", 3), NumberCard("blue", 4)], NumberCard("red", 7), "red")
assert g.play(0)[0] is False and len(g.current_player().hand) == 2 and g.turn == 0

g = setup([NumberCard("red", 1), NumberCard("blue", 2)], NumberCard("red", 7), "red")
p = g.current_player()
assert g.play(0)[0] and g.awaiting_uno and g.turn == 0
assert g.play(0)[0] is False and g.draw_card()[0] is False
assert g.declare_uno()[0] and len(p.hand) == 1 and g.turn == 1 and not g.awaiting_uno

g = setup([NumberCard("red", 1), NumberCard("blue", 2)], NumberCard("red", 7), "red")
p = g.current_player()
g.play(0)
assert g.pass_turn()[0] and len(p.hand) == 3 and g.turn == 1

g = setup([NumberCard("red", 1), NumberCard("blue", 2), NumberCard("blue", 3)], NumberCard("red", 7), "red")
assert g.declare_uno()[0] is False and g.pass_turn()[0] is False and len(g.current_player().hand) == 3

g = setup([ActionCard("red", "skip"), NumberCard("blue", 2)], NumberCard("red", 7), "red")
g.play(0)
g.declare_uno()
assert g.turn == 0

g = setup([ActionCard("red", "draw2")], NumberCard("red", 7), "red")
before = len(g.other_player().hand)
assert g.play(0)[0] and g.get_winner() is g.players[0] and len(g.other_player().hand) == before
assert g.play(0)[0] is False and g.draw_card()[0] is False

g = UnoGame()
g.start()
for _ in range(300):
    g.draw_card()
assert len(g.deck) + len(g.deck.discard_pile) + sum(len(p) for p in g.players) == 108

print("ALL OK")
