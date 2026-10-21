#원래식: byte_140003000[a[i]] =  byte_140003020[i]

#byte_140003020
flag_row_list = "00 4D 51 50 EF FB C3 CF 92 45 4D CF F5 04 40 50 43 63"

# byte_140003000
dic_str = '''63 7C 77 7B F2 6B 6F C5  30 01 67 2B FE D7 AB 76
CA 82 C9 7D FA 59 47 F0  AD D4 A2 AF 9C A4 72 C0
B7 FD 93 26 36 3F F7 CC  34 A5 E5 F1 71 D8 31 15
04 C7 23 C3 18 96 05 9A  07 12 80 E2 EB 27 B2 75
09 83 2C 1A 1B 6E 5A A0  52 3B D6 B3 29 E3 2F 84
53 D1 00 ED 20 FC B1 5B  6A CB BE 39 4A 4C 58 CF
D0 EF AA FB 43 4D 33 85  45 F9 02 7F 50 3C 9F A8
51 A3 40 8F 92 9D 38 F5  BC B6 DA 21 10 FF F3 D2
CD 0C 13 EC 5F 97 44 17  C4 A7 7E 3D 64 5D 19 73
60 81 4F DC 22 2A 90 88  46 EE B8 14 DE 5E 0B DB
E0 32 3A 0A 49 06 24 5C  C2 D3 AC 62 91 95 E4 79
E7 C8 37 6D 8D D5 4E A9  6C 56 F4 EA 65 7A AE 08
BA 78 25 2E 1C A6 B4 C6  E8 DD 74 1F 4B BD 8B 8A
70 3E B5 66 48 03 F6 0E  61 35 57 B9 86 C1 1D 9E
E1 F8 98 11 69 D9 8E 94  9B 1E 87 E9 CE 55 28 DF
8C A1 89 0D BF E6 42 68  41 99 2D 0F B0 54 BB 16'''

flag_list = [int(f,16) for f in flag_row_list.split()]
dic_list =[int(m, 16) for m in dic_str.split()]

# 해당 플래그값을 문자열로 변경하여 출력
def flag_trans(flag_val):
  flag = bytes(flag_val).decode('ascii')
  return flag

#손으로 직접 역연산 시행
handle_flag_list = [82, 101, 112, 108,97, 99, 51, 95, 116, 104, 101, 95, 119, 48, 114, 108, 100, 0]

#index함수를 사용하여 구한 값
index_flag_list = []
for idx in range(len(flag_list)):
  pos = dic_list.index(flag_list[idx])
  index_flag_list.append(pos)

# 손으로 구한거랑 함수사용한 거랑 변환한 문자열 검증 함수
def flag_valid(flag_val1, flag_val2):
  if flag_val1 == flag_val2:
    print("전체 일치")
    return 1
  else:
    print("불일치")
    return 0

# 실제 각자 플래그값 문자열로 계산
index_flag = flag_trans(index_flag_list)
handle_flag = flag_trans(handle_flag_list)

# 플래그 값을 검증해서 아래 처럼 일치하면 결과 주고 서로 다르면 다시 확인
if flag_valid(index_flag, handle_flag):
  print(f"[+]DH{{{index_flag}}}")
else:
  print(f"[-]서로 다르니 다시 확인하세요")  







  
  

