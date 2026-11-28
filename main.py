"""MINI UNO 실행 파일: python main.py"""
import tkinter as tk

from game import UnoGame
from gui import GameView


def main():
    root = tk.Tk()
    game = UnoGame()
    ok, msg = game.start()

    view = GameView(root, game)
    view.message, view.message_ok = msg, ok
    view.show_ready_screen()
    root.mainloop()


if __name__ == '__main__':
    main()
