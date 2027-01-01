# 겨울 과정 Day 1 — 노트북에 Ubuntu 를 깔고 개발 환경 만들기

| 페이지 | 주소 |
| --- | --- |
| 📖 강의 가이드 | https://imguru-mooc.github.io/bootcamp2/MV-day1/MV_Day1_guide.html |
| 🎬 애니메이션 | https://imguru-mooc.github.io/bootcamp2/MV-day1/animation.html |
| 📝 복습 워크시트 | https://imguru-mooc.github.io/bootcamp2/MV-day1/review_quiz.html |

## git 으로 이 폴더만 받기 (Ubuntu)

```bash
sudo apt install -y git                 # 처음 한 번
cd ~
git clone --depth 1 --filter=blob:none --sparse https://github.com/imguru-mooc/bootcamp2.git
cd ~/bootcamp2
git sparse-checkout set MV-day1         # 이 폴더만 꺼내기
mkdir -p ~/work && cp -r MV-day1 ~/work/
cd ~/work/MV-day1                       # 작업은 늘 사본에서
xdg-open MV_Day1_guide.html             # 가이드 열기
```

새로 올라온 자료는 `cd ~/bootcamp2 && git pull` 로 이어 받습니다. 자세한 설명과 한 줄 스크립트 (`ja_get.sh`) 는 가이드 3교시 Step 3 ~ 5 에 있습니다.

## 폴더

| 폴더 · 파일 | 내용 |
| --- | --- |
| `exercises/` | 여러분이 고치는 곳 — vi 미션 · 빈칸 6 · 7 · 직접 구현 7 · 8 |
| `examples/` | 그대로 실행하는 예제 (`ex6b.py` 는 일부러 틀린 프로그램) |
| `checks/` | 점검 3 ~ 8 |
| `data/mess/` | 5교시에 정리할 연습 폴더의 원본 |
| `sysinfo.py` · `jacommon.py` | 예제와 점검이 함께 쓰는 도구 |
