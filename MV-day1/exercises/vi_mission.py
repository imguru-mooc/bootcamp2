# vi 미션 — 아래 다섯 가지를 vi 로 고치고 :wq 로 저장합니다.
# M1  DELETE_ME 가 있는 줄을 지운다                        힌트: dd
# M2  colour 를 모두 color 로 바꾼다 (이 머리말 포함)         힌트: :%s/colour/color/g
# M3  TODO_UNCOMMENT 아랫줄의 주석 기호 '# ' 를 지운다        힌트: 0 으로 줄 처음 → w → x x
# M4  들여쓰기가 틀린 return 줄을 4칸으로 맞춘다              힌트: 0 → i → 공백 2칸 → Esc   (>> 는 4칸을 더해 6칸이 된다)
# M5  파일 맨 끝에 print(describe("red")) 한 줄을 추가한다    힌트: G → o → Ctrl+d (저절로 생긴 들여쓰기 지우기) → 입력
def describe(colour):
    names = {"red": "빨강", "green": "초록", "blue": "파랑"}
    x = 1  # DELETE_ME
    # TODO_UNCOMMENT
    # label = names.get(colour, "모름")
  return f"{colour} = {label}"
