"""UNO 디자인 미리보기 전용. 게임 규칙/상태/이벤트 연결은 포함되지 않습니다."""
from pathlib import Path
import tkinter as tk
from PIL import Image, ImageTk

BASE = Path(__file__).resolve().parent
BG, PANEL, TEXT, MUTED = '#10192C', '#17243A', '#ffffff', '#b2c4d9'

class DesignPreview:
    def __init__(self, root):
        self.root = root
        root.title('Mini UNO | Design Preview Only')
        root.geometry('1060x750')
        root.configure(bg=BG)
        self.images = []  # PhotoImage 참조 유지용 (게임 데이터가 아님)
        header = tk.Frame(root, bg=BG)
        header.pack(fill='x', padx=28, pady=(20, 12))
        tk.Label(header, text='MINI  UNO', font=('Arial', 25, 'bold'), bg=BG, fg=TEXT).pack(side='left')
        tk.Label(header, text='STATIC UI  /  NO GAME LOGIC', font=('Arial', 10), bg=BG, fg=MUTED).pack(side='right')
        table = tk.Frame(root, bg=PANEL)
        table.pack(fill='both', expand=True, padx=28, pady=8)
        tk.Label(table, text='OPPONENT  •  SAMPLE CARDS', bg=PANEL, fg=MUTED, font=('Arial', 11, 'bold')).pack(pady=(18, 8))
        opp = tk.Frame(table, bg=PANEL); opp.pack()
        for _ in range(5): self.card(opp, 'back.png', 50, 74)
        center = tk.Frame(table, bg=PANEL); center.pack(expand=True)
        for label, name in [('DRAW PILE', 'back.png'), ('DISCARD PILE', 'red_5.png')]:
            area = tk.Frame(center, bg=PANEL); area.pack(side='left', padx=28)
            tk.Label(area, text=label, bg=PANEL, fg=MUTED, font=('Arial', 10)).pack(pady=8)
            self.card(area, name, 108, 160)
        tk.Label(table, text='Your game logic will control the turn, cards, and rules.', bg=PANEL, fg=MUTED, font=('Arial', 10)).pack(pady=(0, 20))
        hand_header = tk.Frame(root, bg=BG);hand_header.pack(fill='x', padx=32, pady=(8, 6))
        tk.Label(hand_header, text='YOUR HAND  •  SAMPLE', bg=BG, fg=TEXT, font=('Arial', 14, 'bold')).pack(side='left')
        # 버튼은 시각적 위치만 확인. command 및 바인딩 없음.
        tk.Button(hand_header, text='UNO!', bg='#F04459', fg='white', relief='flat', font=('Arial', 12, 'bold'), padx=14).pack(side='right', padx=5)
        tk.Button(hand_header, text='+ DRAW', bg='#273B5B', fg='white', relief='flat', font=('Arial', 12, 'bold'), padx=14).pack(side='right', padx=5)
        hand = tk.Frame(root, bg=BG);hand.pack(pady=(7, 22))
        for name in ['blue_2.png','yellow_7.png','red_draw2.png','green_4.png','wild_wild.png']:
            self.card(hand, name, 85, 126)

    def card(self, parent, filename, width, height):
        img = Image.open(BASE / 'assets' / 'cards' / filename).resize((width,height), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        self.images.append(photo)
        tk.Label(parent, image=photo, bd=0, bg=parent['bg']).pack(side='left', padx=6)

if __name__ == '__main__':
    root = tk.Tk()
    DesignPreview(root)
    root.mainloop()
