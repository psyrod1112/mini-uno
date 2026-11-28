from pathlib import Path
import tkinter as tk
import tkinter.font as tkfont
from PIL import Image, ImageTk

BASE = Path(__file__).resolve().parent
CARD_DIR = BASE / 'assets' / 'cards'

BG, PANEL, TEXT, MUTED = '#10192C', '#17243A', '#ffffff', '#b2c4d9'
HIGHLIGHT = '#FFD84D'
ERROR = '#FF8A8A'

COLOR_HEX = {'red': '#E5383B', 'yellow': '#F7C531', 'green': '#3BAA5C', 'blue': '#2F7DE1'}
COLOR_KO = {'red': '빨강', 'yellow': '노랑', 'green': '초록', 'blue': '파랑'}

# 한글이 깨지지 않도록 OS별로 설치된 한글 폰트를 골라 씀 (GameView 생성 시 결정)
FONT_CANDIDATES = ('Malgun Gothic', '맑은 고딕', 'Apple SD Gothic Neo', 'AppleGothic',
                   'Noto Sans CJK KR', 'Noto Sans KR', 'NanumGothic', 'NanumBarunGothic')
FONT = 'TkDefaultFont'


def pick_font(root):
    available = set(tkfont.families(root))
    for name in FONT_CANDIDATES:
        if name in available:
            return name
    return 'TkDefaultFont'


OPP_W, OPP_H = 50, 74
PILE_W, PILE_H = 108, 160
HAND_W, HAND_H = 85, 126
HAND_AREA = 1000
OPP_AREA = 900


def card_image_name(card):
    if card.color is None:
        return f'wild_{card.value}.png'
    return f'{card.color}_{card.value}.png'


class GameView:
    def __init__(self, root, game):
        global FONT
        FONT = pick_font(root)
        self.root = root
        self.game = game
        self.message = ''
        self.message_ok = True
        self.overlay = None
        self.images = {}

        root.title('Mini UNO')
        root.geometry('1060x750')
        root.configure(bg=BG)

        header = tk.Frame(root, bg=BG)
        header.pack(fill='x', padx=28, pady=(20, 12))
        tk.Label(header, text='MINI  UNO', font=(FONT, 25, 'bold'), bg=BG, fg=TEXT).pack(side='left')
        self.turn_label = tk.Label(header, text='', font=(FONT, 14, 'bold'), bg=BG, fg=TEXT)
        self.turn_label.pack(side='right')

        table = tk.Frame(root, bg=PANEL)
        table.pack(fill='both', expand=True, padx=28, pady=8)
        self.opp_label = tk.Label(table, text='', bg=PANEL, fg=MUTED, font=(FONT, 11, 'bold'))
        self.opp_label.pack(pady=(18, 8))
        self.opp_frame = tk.Frame(table, bg=PANEL)
        self.opp_frame.pack()

        center = tk.Frame(table, bg=PANEL)
        center.pack(expand=True)

        draw_area = tk.Frame(center, bg=PANEL)
        draw_area.pack(side='left', padx=28)
        tk.Label(draw_area, text='DRAW PILE', bg=PANEL, fg=MUTED, font=(FONT, 10)).pack(pady=8)
        self.draw_pile = self.card(draw_area, 'back.png', PILE_W, PILE_H)
        self.draw_pile.configure(cursor='hand2')
        self.draw_pile.bind('<Button-1>', lambda e: self._on_draw_pile_click())
        self.deck_count_label = tk.Label(draw_area, text='', bg=PANEL, fg=MUTED, font=(FONT, 10))
        self.deck_count_label.pack(pady=(6, 0))

        discard_area = tk.Frame(center, bg=PANEL)
        discard_area.pack(side='left', padx=28)
        tk.Label(discard_area, text='DISCARD PILE', bg=PANEL, fg=MUTED, font=(FONT, 10)).pack(pady=8)
        self.discard_frame = tk.Frame(discard_area, bg=PANEL)
        self.discard_frame.pack()
        color_row = tk.Frame(discard_area, bg=PANEL)
        color_row.pack(pady=(6, 0))
        self.color_box = tk.Frame(color_row, width=18, height=18, bg=PANEL)
        self.color_box.pack(side='left', padx=(0, 6))
        self.color_label = tk.Label(color_row, text='', bg=PANEL, fg=TEXT, font=(FONT, 10, 'bold'))
        self.color_label.pack(side='left')

        self.msg_label = tk.Label(table, text='', bg=PANEL, fg=MUTED, font=(FONT, 11))
        self.msg_label.pack(pady=(0, 20))

        hand_header = tk.Frame(root, bg=BG)
        hand_header.pack(fill='x', padx=32, pady=(8, 6))
        self.hand_label = tk.Label(hand_header, text='', bg=BG, fg=TEXT, font=(FONT, 14, 'bold'))
        self.hand_label.pack(side='left')
        self.uno_button = tk.Button(hand_header, text='UNO!', bg='#F04459', fg='white', relief='flat',
                                    font=(FONT, 12, 'bold'), padx=14, command=self.on_uno_click)
        self.uno_button.pack(side='right', padx=5)
        self.draw_button = tk.Button(hand_header, text='+ DRAW', bg='#273B5B', fg='white', relief='flat',
                                     font=(FONT, 12, 'bold'), padx=14, command=self.on_draw_click)
        self.draw_button.pack(side='right', padx=5)

        self.hand_frame = tk.Frame(root, bg=BG)
        self.hand_frame.pack(pady=(7, 22))

    def photo(self, filename, width, height):
        key = (filename, width, height)
        if key not in self.images:
            img = Image.open(CARD_DIR / filename).resize((width, height), Image.Resampling.LANCZOS)
            self.images[key] = ImageTk.PhotoImage(img)
        return self.images[key]

    def card(self, parent, filename, width, height, padx=6):
        try:
            label = tk.Label(parent, image=self.photo(filename, width, height), bd=0, bg=parent['bg'])
        except FileNotFoundError:
            label = tk.Label(parent, text=filename, width=10, height=4, bg='#444', fg='white')
        label.pack(side='left', padx=padx)
        return label

    @staticmethod
    def clear(frame):
        for widget in frame.winfo_children():
            widget.destroy()

    @staticmethod
    def fit(count, area, max_w, max_h, gap, min_w):
        width = max(min_w, min(max_w, area // max(count, 1) - gap))
        return width, round(width * max_h / max_w)

    def render(self):
        game = self.game
        player = game.current_player()
        other = game.other_player()
        waiting = game.awaiting_uno

        self.turn_label.config(text=f'{player.name} 차례')

        self.clear(self.opp_frame)
        uno_alert = '   UNO!' if other.uno_declared and len(other.hand) == 1 else ''
        self.opp_label.config(text=f'OPPONENT  •  {other.name}  ({len(other.hand)}장){uno_alert}',
                              fg=HIGHLIGHT if uno_alert else MUTED)
        w, h = self.fit(len(other.hand), OPP_AREA, OPP_W, OPP_H, gap=8, min_w=14)
        for _ in other.hand:
            self.card(self.opp_frame, 'back.png', w, h, padx=3)

        self.clear(self.discard_frame)
        if game.top_card is not None:
            self.card(self.discard_frame, card_image_name(game.top_card), PILE_W, PILE_H)
        color = game.current_color
        self.color_box.config(bg=COLOR_HEX.get(color, PANEL))
        self.color_label.config(text=f'현재 색: {COLOR_KO.get(color, "-")}')

        self.deck_count_label.config(text=f'{len(game.deck)}장' if game.deck is not None else '')

        self.msg_label.config(text=self.message, fg=MUTED if self.message_ok else ERROR)

        self.clear(self.hand_frame)
        self.hand_label.config(text=f'YOUR HAND  •  {player.name}  ({len(player.hand)}장)')
        playable = [] if waiting else player.playable_indices(game.top_card, color)
        slot_extra, min_w = 12, 44
        per_row = max(1, min(len(player.hand), HAND_AREA // (min_w + slot_extra)))
        w, h = self.fit(per_row, HAND_AREA, HAND_W, HAND_H, gap=slot_extra, min_w=min_w)
        for i, card in enumerate(player.hand):
            border = tk.Frame(self.hand_frame, bg=HIGHLIGHT if i in playable else BG, padx=3, pady=3)
            border.grid(row=i // per_row, column=i % per_row, padx=3, pady=2)
            label = self.card(border, card_image_name(card), w, h, padx=0)
            if not waiting:
                label.configure(cursor='hand2')
                label.bind('<Button-1>', lambda e, i=i: self.on_card_click(i))

        if waiting:
            self.draw_button.config(text='턴 넘기기', command=self.on_pass_click, bg='#5B3A27')
            self.uno_button.config(bg='#FF2D4A', font=(FONT, 14, 'bold'))
        else:
            self.draw_button.config(text='+ DRAW', command=self.on_draw_click, bg='#273B5B')
            self.uno_button.config(bg='#F04459', font=(FONT, 12, 'bold'))

    def on_card_click(self, index):
        if self.game.awaiting_uno:
            return
        card = self.game.current_player().hand[index]
        if card.is_wild():
            self.ask_color(index)
        else:
            self.after_action(lambda: self.game.play(index))

    def on_draw_click(self):
        self.after_action(self.game.draw_card)

    def _on_draw_pile_click(self):
        if not self.game.awaiting_uno:
            self.on_draw_click()

    def on_uno_click(self):
        self.after_action(self.game.declare_uno)

    def on_pass_click(self):
        self.after_action(self.game.pass_turn)

    def after_action(self, action):
        before = self.game.turn
        ok, msg = action()
        self.message, self.message_ok = msg, ok

        if self.game.get_winner() is not None:
            self.show_result()
        elif self.game.turn != before:
            self.show_ready_screen()
        else:
            self.render()

    def ask_color(self, index):
        popup = tk.Toplevel(self.root, bg=PANEL)
        popup.title('색 선택')
        popup.resizable(False, False)
        popup.transient(self.root)

        tk.Label(popup, text='바꿀 색을 고르세요', bg=PANEL, fg=TEXT,
                 font=(FONT, 13, 'bold')).pack(padx=24, pady=(18, 10))
        row = tk.Frame(popup, bg=PANEL)
        row.pack(padx=20, pady=(0, 20))

        def choose(color):
            popup.destroy()
            self.after_action(lambda: self.game.play(index, color))

        for color in ['red', 'yellow', 'green', 'blue']:
            tk.Button(row, text=COLOR_KO[color], bg=COLOR_HEX[color], fg='white',
                      activebackground=COLOR_HEX[color], relief='flat', width=6,
                      font=(FONT, 12, 'bold'), command=lambda c=color: choose(c)).pack(side='left', padx=5)

        popup.protocol('WM_DELETE_WINDOW', popup.destroy)
        popup.update_idletasks()
        x = self.root.winfo_rootx() + (self.root.winfo_width() - popup.winfo_width()) // 2
        y = self.root.winfo_rooty() + (self.root.winfo_height() - popup.winfo_height()) // 2
        popup.geometry(f'+{x}+{y}')
        popup.grab_set()

    def _make_overlay(self):
        self._close_overlay()
        self.overlay = tk.Frame(self.root, bg=BG)
        self.overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.overlay.lift()
        return self.overlay

    def _close_overlay(self):
        if self.overlay is not None:
            self.overlay.destroy()
            self.overlay = None

    def show_ready_screen(self):
        cover = self._make_overlay()
        box = tk.Frame(cover, bg=BG)
        box.place(relx=0.5, rely=0.5, anchor='center')

        widgets = [
            tk.Label(box, text=f'{self.game.current_player().name} 차례',
                     bg=BG, fg=TEXT, font=(FONT, 32, 'bold')),
            tk.Label(box, text=self.message, bg=BG, fg=MUTED, font=(FONT, 13)),
            tk.Label(box, text='— 클릭해서 시작 —', bg=BG, fg=HIGHLIGHT, font=(FONT, 14, 'bold')),
        ]
        for widget in widgets:
            widget.pack(pady=10)

        def start(_event=None):
            self._close_overlay()
            self.render()

        for widget in [cover, box, *widgets]:
            widget.configure(cursor='hand2')
            widget.bind('<Button-1>', start)

    def show_result(self):
        cover = self._make_overlay()
        box = tk.Frame(cover, bg=BG)
        box.place(relx=0.5, rely=0.5, anchor='center')

        winner = self.game.get_winner()
        tk.Label(box, text='★', bg=BG, fg=HIGHLIGHT, font=(FONT, 48)).pack()
        tk.Label(box, text=f'{getattr(winner, "name", winner)} 승리!',
                 bg=BG, fg=TEXT, font=(FONT, 32, 'bold')).pack(pady=10)

        buttons = tk.Frame(box, bg=BG)
        buttons.pack(pady=20)
        tk.Button(buttons, text='다시하기', bg='#F04459', fg='white', relief='flat',
                  font=(FONT, 13, 'bold'), padx=18, command=self.restart).pack(side='left', padx=8)
        tk.Button(buttons, text='종료', bg='#273B5B', fg='white', relief='flat',
                  font=(FONT, 13, 'bold'), padx=18, command=self.root.destroy).pack(side='left', padx=8)

    def restart(self):
        ok, msg = self.game.start()
        self.message, self.message_ok = msg, ok
        self.show_ready_screen()
