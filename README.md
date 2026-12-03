# DisplayGalmuri

[갈무리](https://github.com/quiple/galmuri)의 화소를 둥근 점 하나씩으로 다시 그린 도트 매트릭스 폰트입니다. 반각 8 × 16, 전각 16 × 16 칸에 글자를 꽉 채워, 전광판이나 초창기 단말기 화면처럼 보입니다.

- 한글 11,172자, 가나, 한자 약 6,500자, 라틴, 기호, 상자 그리기 문자가 있습니다.
- 한글·가나·한자는 갈무리14, 그 밖의 반각 글자는 갈무리 모노11을 바탕으로 합니다. 출력 가능한 ASCII 95자, 악센트 붙은 라틴, 자주 쓰는 기호, 상자 그리기 문자는 8 × 16 칸에 맞게 새로 그렸습니다.
- 굵기 100~900의 가변 폰트입니다. 굵기는 켜진 점의 크기입니다(100은 칸의 45%, 400은 84%, 900은 110%).
- 16진 숫자 평자(U+F100~F10F)와 갖은자(U+F110~F11F)가 들어 있습니다. 둘 다 반각입니다.
- 코딩 리거처 15개: `->` `<-` `<->` `-->` `<--` `=>` `<=>` `==>` `<==` `==` `===` `!=` `!==` `<=`(⩽) `>=`(⩾). 원래 글자 수만큼의 칸을 차지해서 열이 어긋나지 않습니다(`liga`, `calt`).
- 1em은 점 14.55개이고, 줄 높이는 16점(1.1em)입니다. 점이 화면 화소와 딱 맞는 크기는 14.55px의 배수(약 11pt, 22pt, 33pt)입니다.
- [웹에서 미리보기](https://dj-lumiere.github.io/display-galmuri/) · [내려받기](https://github.com/dj-lumiere/display-galmuri/releases/latest)

## 두 가지 폰트

| 파일 | 내용 |
|---|---|
| `fonts/DisplayGalmuri.ttf` | 켜진 점만 그립니다. 어느 프로그램에서나 쓸 수 있습니다. |
| `fonts/DisplayGalmuriLED.ttf` | 글자마다 칸 전체에 꺼진 점을 깔고, 그 위에 켜진 점을 그리는 컬러 폰트(COLR/CPAL)입니다. |

LED 폰트의 켜진 점은 글자색을 따르고, 꺼진 점은 팔레트 색 0번입니다. 기본 팔레트는 반투명 회색이고, 호박색·녹색·빨강 팔레트도 들어 있습니다. 컬러 폰트를 지원하지 않는 프로그램(대부분의 터미널 등)에서는 켜진 점만 보입니다. 줄 간격을 16점(`calc(1em * 1600 / 1455)`, 약 1.1)으로 두면 줄과 줄 사이의 꺼진 점도 한 칸 간격으로 이어집니다.

## 웹에서 쓰기

```css
@font-face {
  font-family: "DisplayGalmuri LED";
  src: url("DisplayGalmuriLED.woff2") format("woff2");
  font-weight: 100 900;
}
@font-palette-values --amber {
  font-family: "DisplayGalmuri LED";
  override-colors: 0 #3a2618;      /* 꺼진 점 */
}
.display {
  font-family: "DisplayGalmuri LED";
  font-palette: --amber;
  color: #ffa828;                  /* 켜진 점 */
  background: #120e0b;
  line-height: calc(1em * 1600 / 1455);  /* 16 dots, 1.1em */
}
```

## 평자와 갖은자

16진 숫자 두 벌입니다. 둘 다 반각이고, 이름은 마 미 모 무 나 니 노 누 타 티 토 투 카 키 코 쿠(0~F)입니다.

- **평자**(U+F100~F10F): 손으로 쓰는 숫자입니다. 0~7은 저마다 다른 모양(O ϟ ɣ ε 계단 ζ 닫힌 ✕ 다리 달린 괄호)이고, 8~F는 같은 모양에 세로획을 더한 것입니다(8은 0의 고리가 마름모가 됨).
- **갖은자**(U+F110~F11F): 고쳐 쓰기를 막는 정식 숫자입니다. 세로획에 위 표시(높은 두 비트)와 아래 표시(낮은 두 비트)가 하나씩 붙습니다. 표시는 가로획, ∧, ∨, 고리이고 늘 두 자리가 다 채워져서, 어느 숫자에 획을 더해도 다른 숫자가 되지 않습니다. 값은 위 × 4 + 아래입니다.

## 만든 방법

`tools/build_dg.py`가 갈무리 모노11과 갈무리14(2.40.4)의 화소를 읽어 점으로 바꿉니다. 점 하나가 글리프 하나이고, 모든 글자가 이 점을 참조하는 합성 글리프라서 가변 축은 점 하나에만 있습니다. 새로 그린 글자는 `tools/ascii16.py`(ASCII), `tools/extra16.py`(악센트 라틴, 기호, 상자 그리기), `tools/hexdigits.py`(평자, 갖은자)에 있습니다.

```sh
GALMURI_MONO11=GalmuriMono11.ttf GALMURI14=Galmuri14.ttf python tools/build_dg.py out
```

## 라이선스

- **폰트** (`fonts/`): SIL Open Font License 1.1입니다(`OFL.txt`). 갈무리(이민서)의 저작권 표시를 함께 담았습니다.
- **빌드 스크립트** (`tools/`): MIT 라이선스입니다(`tools/LICENSE`).
- 이 폰트는 갈무리의 제작자가 만들거나 후원한 것이 아닙니다.
