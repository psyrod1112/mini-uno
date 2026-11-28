# MINI UNO

Python 객체지향 프로그래밍 수업을 위한 로컬 2인 UNO 카드게임입니다. 한 대의 PC에서 두 사람이 번갈아 플레이합니다.

## 주요 기능

- 색상·숫자·기호에 따른 카드 내기
- +2, Skip, Reverse, Wild, Wild +4 카드 효과
- UNO 선언(미선언 시 2장 벌칙) 및 승패 판정
- 턴 전환 시 손패를 가리는 2인 교대 플레이

## 게임 규칙 요약

- 시작 시 각자 5장, 시작 카드는 숫자 카드
- 같은 색 또는 같은 숫자·기호 카드만 낼 수 있으며, Wild는 언제나 가능
- Skip / Reverse: 상대 턴을 건너뜀 (2인 게임이라 Reverse는 Skip과 동일)
- +2 / Wild +4: 상대가 2장 / 4장을 뽑고 내 턴 유지
- 손패가 1장 남으면 UNO 선언, 선언하지 않고 넘기면 2장 추가
- 손패를 먼저 모두 낸 사람이 승리

## 실행 방법

Python 3, Tkinter, Pillow가 필요합니다.

```bash
python -m pip install pillow
python main.py            # GUI 게임
python console_play.py    # 터미널 버전
```

### Linux 참고

- apt로 설치한 Pillow는 `sudo apt install python3-tk python3-pil.imagetk` 가 필요합니다.
- uv로 설치한 Python은 Tk가 시스템 폰트를 읽지 못해 한글이 깨집니다. 시스템 Python(`/usr/bin/python3 main.py`)으로 실행하세요.

## 테스트

```bash
python test_ad.py   # Card, Deck
python test_b.py    # Player, UnoGame
```

## 파일 구성

| 파일 | 역할 |
|---|---|
| `card.py` | 카드 클래스와 제출 가능 여부 판정 |
| `deck.py` | 108장 덱 생성, 섞기, 뽑기, 버린 더미 |
| `player.py` | 손패 관리, UNO 선언, 승리 확인 |
| `game.py` | 게임 규칙, 턴 진행, 특수 카드 효과 (`UnoGame`) |
| `gui.py` | Tkinter 화면 (`GameView`) |
| `main.py` | GUI 실행 진입점 |
| `console_play.py` | 터미널 버전 |
| `test_ad.py`, `test_b.py` | 테스트 |
| `assets/cards/` | 카드 이미지 |
| `Mini_UNO_프로젝트_기획서.pdf` | 기획서 |
| `uno_design_kit/` | 초기 디자인 키트 (정적 미리보기) |
