"""MINI UNO 콘솔 실행기 — B의 게임 로직을 GUI 없이 검증하는 용도.

입력: 숫자 = 그 번호의 카드 내기 / d = 뽑기 / u = UNO! / p = 턴 넘기기 / q = 종료
"""
from game import UnoGame

COLOR_INPUT = {
    "r": "red", "red": "red", "빨": "red", "빨강": "red",
    "y": "yellow", "yellow": "yellow", "노": "yellow", "노랑": "yellow",
    "g": "green", "green": "green", "초": "green", "초록": "green",
    "b": "blue", "blue": "blue", "파": "blue", "파랑": "blue",
}


def print_state(game):
    player = game.current_player()
    other = game.other_player()
    print("\n" + "=" * 46)
    print(f"[{player.name} 차례]   상대 {other.name}: {len(other.hand)}장")
    print(f"중앙 카드: {game.top_card}   현재 색: {game.current_color}")

    playable = player.playable_indices(game.top_card, game.current_color)
    print("내 손패 (* = 낼 수 있음):")
    for i, card in enumerate(player.hand):
        mark = "*" if i in playable else " "
        print(f"  {mark} {i}: {card}")

    if game.awaiting_uno:
        print("손패가 1장! → u = UNO! 선언 / p = 턴 넘기기 (미선언 벌칙 2장)")
    else:
        print("번호 = 카드 내기 / d = 뽑기 / q = 종료")


def ask_color():
    while True:
        text = input("색 선택 (r/y/g/b): ").strip().lower()
        if text in COLOR_INPUT:
            return COLOR_INPUT[text]
        print("r, y, g, b 중에서 고르세요.")


def handle_command(game, command):
    """명령 하나를 처리하고 (성공여부, 메시지)를 돌려준다."""
    if command == "d":
        return game.draw_card()
    if command == "u":
        return game.declare_uno()
    if command == "p":
        return game.pass_turn()
    if command.isdigit():
        index = int(command)
        hand = game.current_player().hand
        if 0 <= index < len(hand) and hand[index].is_wild() and not game.awaiting_uno:
            return game.play(index, ask_color())
        return game.play(index)
    return False, "알 수 없는 입력입니다."


def main():
    game = UnoGame()
    ok, msg = game.start()
    print(msg)

    while game.get_winner() is None:
        print_state(game)
        try:
            command = input("> ").strip().lower()
        except EOFError:
            print("\n입력이 끝나서 종료합니다.")
            return
        if command == "q":
            print("게임을 종료합니다.")
            return

        ok, msg = handle_command(game, command)
        print(("✔ " if ok else "✘ ") + str(msg))

    winner = game.get_winner()
    print("\n" + "=" * 46)
    print(f"🏆 {getattr(winner, 'name', winner)} 승리!")


if __name__ == "__main__":
    main()
