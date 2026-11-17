# MINI UNO — 디자인 및 카드 리소스만 제공

이 패키지에는 **게임 구현이 없습니다.** 실행되는 파일은 디자인을 확인하기 위한 정적인 화면입니다.

## 제공되는 것
- `assets/cards/`: PNG 카드 55장 (빨강/파랑/초록/노랑 숫자 0~9, Skip, Reverse, +2 = 52장 / Wild, Wild +4 = 2장 / 카드 뒷면 = 1장)
- `preview.png`: 화면 콘셉트 이미지
- `preview_gui.py`: Tkinter로 만든 **정적 디자인 미리보기**. 예시 카드 이미지와 버튼 외에는 아무것도 없음

## 제공하지 않는 것 (팀원 구현 영역)
- Card, Deck, Player, Game 등 클래스 **전부**
- 카드 생성, 배분, 셔플, 카드 유효성 검사
- 턴 진행, +2/Skip/Reverse/Wild 효과, UNO 선언, 승패 판정
- 버튼 이벤트 연결, 동적 손패 렌더링, 화면 갱신
- AI 상대 로직

## 미리보기 실행

```bash
pip install pillow
python preview_gui.py
```

일부 Linux에서는 `sudo apt install python3-tk`가 필요할 수 있습니다.

## 참고
- 이것은 UNO를 주제로 한 **비공식 교육용** 그래픽 리소스입니다. 로고/카드 디자인은 독자적으로 제작한 간소화된 형태입니다.
- 카드 이미지는 UI 표현용으로 각 유형 1개씩이며 덱에서 필요한 중복 매수는 직접 구성하세요.
- `preview_gui.py` 안의 예시 카드들은 실제 데이터나 게임 상태가 아닙니다.
