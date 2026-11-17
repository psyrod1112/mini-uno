# MINI UNO

Python 객체지향 프로그래밍 수업을 위한 로컬 2인 UNO 카드게임 프로젝트입니다. 한 대의 PC에서 두 사람이 번갈아 플레이하는 GUI 게임을 목표로 합니다.

## 주요 기능

- 색상·숫자·기호에 따른 카드 내기
- +2, Skip, Reverse, Wild, Wild +4 카드 효과
- UNO 선언 및 승패 판정
- 한 PC에서 번갈아 진행하는 2인 플레이

## 현재 상태

현재 저장소에는 카드 이미지와 **정적 GUI 미리보기**가 포함되어 있습니다. 게임 규칙 처리, 턴 진행, 버튼 이벤트 등 실제 게임 기능은 아직 구현되어 있지 않습니다.

## 미리보기 실행

Python 3와 Tkinter가 필요합니다. Pillow를 설치한 뒤 실행하세요.

```bash
python -m pip install pillow
python uno_design_kit/preview_gui.py
```

일부 Linux 환경에서는 Tkinter 설치를 위해 `python3-tk` 패키지가 별도로 필요할 수 있습니다.

## 파일 구성

- `Mini_UNO_프로젝트_기획서.pdf`: 프로젝트 기획 및 게임 규칙
- `uno_design_kit/assets/cards/`: 카드 이미지 리소스
- `uno_design_kit/preview.png`: 화면 콘셉트 이미지
- `uno_design_kit/preview_gui.py`: 정적 화면 미리보기
