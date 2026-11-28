from card import Card
from deck import Deck

d = Deck()
assert len(d.cards) == 108
assert sum(c.kind == "wild" for c in d.cards) == 8

r7, b7, b3, r3 = Card("red", 7, "number"), Card("blue", 7, "number"), Card("blue", 3, "number"), Card("red", 3, "number")
assert b7.is_playable_on(r7, "red")
assert Card("blue", "skip", "action").is_playable_on(Card("red", "skip", "action"), "red")
assert not b3.is_playable_on(r7, "red")
w = Card(None, "wild", "wild")
assert b3.is_playable_on(w, "blue") and not r3.is_playable_on(w, "blue")
assert w.is_playable_on(r7, "red")
assert str(r7) == "red 7" and str(w) == "wild wild4".replace("wild4", "wild")

d = Deck()
s = d.draw_start_card()
assert s.kind == "number" and d.top() is s and len(d.cards) == 107
for _ in range(120):
    c = d.draw()
    assert c is not None
    d.discard(c)
assert len(d.cards) + len(d.discard_pile) == 108
print("ALL OK")
