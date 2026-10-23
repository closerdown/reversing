# 💻 Dreamhack Reversing Challenge PoC

드림핵(Dreamhack) 플랫폼의 리버싱(Reversing) 워게임 문제들을 분석하고 해결한 익스플로잇 및 역연산(PoC) 코드를 아카이빙하는 저장소입니다.

---

## 📌 문제 풀이 현황

| 번호 | 문제 이름 | 카테고리 | 관련 개념 / 핵심 취약점 | 풀이 코드 | 출처 링크 |
| :---: | :--- | :---: | :--- | :---: | :---: |
| 03 | rev-basic-3 | Roadmap | XOR 연산 분석 및 역연산 스크립트 작성 | [Go to Code](./rev-basic-03.py) | [Dreamhack](https://dreamhack.io/wargame/challenges/17) |
| 04 | rev-basic-4 | Roadmap | 니블 스왑 `(x<<4)\|(x>>4)` — 자기역원 특성 이용 복원 | [Go to Code](./rev-basic-04.py) | [Dreamhack](https://dreamhack.io/wargame/challenges/18) |
| 05 | rev-basic-5 | Roadmap | 인접 바이트 합 제약 `a[i]+a[i+1]` — 뒤에서부터 역계산 | [Go to Code](./rev-basic-05.py) | [Dreamhack](https://dreamhack.io/wargame/challenges/19) |
| 06 | rev-basic-6 | Roadmap | 바이트 치환 테이블(룩업) 분석 및 역매핑 | [Go to Code](./rev-basic-06.py) | [Dreamhack](https://dreamhack.io/wargame/challenges/20) |
| 07 | rev-basic-7 | Roadmap | 비트 회전(ROL) + 인덱스 XOR — ROR·XOR 역연산 | [Go to Code](./rev-basic-07.py) | [Dreamhack](https://dreamhack.io/wargame/challenges/21) |
| 08 | custom_encoding | Reversing | 위치 종속 치환(`TABLE[(idx + i + 3) % 62]`) — 인덱스 역산 복원 | [Go to Code](./custom_encoding.py) | [Dreamhack](https://dreamhack.io/wargame/challenges/2904) |

---

## 🛠️ 분석 환경

- **Language:** Python 3.x
- **Tools:** IDA Pro / Ghidra

---

## 📂 디렉터리 구조

```
reversing/
├── README.md
├── rev-basic-03.py      # XOR 역연산 PoC
├── rev-basic-04.py      # 니블 스왑 역연산
├── rev-basic-05.py      # 인접 바이트 합 역계산
├── rev-basic-06.py      # 치환 테이블 역매핑
├── rev-basic-07.py      # ROL + XOR 역연산
└── custom_encoding.py   # 위치 종속 치환 역연산
```

---

## 🚀 실행 방법

```bash
python3 rev-basic-03.py   # 문제 번호에 맞게 실행
```

---

> 본 저장소의 코드는 학습 및 연구 목적으로 작성되었습니다.
> 무단 사용에 따른 책임은 사용자 본인에게 있습니다.
