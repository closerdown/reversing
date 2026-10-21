row_flag = '''52 DF B3 60 F1 8B 1C B5  57 D1 9F 38 4B 29 D9 26
7F C9 A3 E9 53 18 4F B8  6A CB 87 58 5B 39 1E'''


row_flag_list = [m for m in row_flag.split()]

# xor후 ROI 연산에 반대로 ROR 연산 사용함수
def xor_ror_trans(row_flag_list): 
  ror_flag = [0] * len(row_flag_list)
  
  for i in range(len(row_flag_list)):
    xor_flag = int(row_flag_list[i], 16) ^ i
    
    shift_count = i & 7
    
    if shift_count == 0:
      ror_flag[i] = xor_flag
    else:
      # 여기서 ROI(배열, 옮길 비트수) 여서 ROR을 통해 오른쪽으로 비트연산 후, 다시 왼쪽으로는 업어진 비트를 복원하기 위해 이렇게 계산
      ror_flag[i] = (xor_flag >> shift_count) | ((xor_flag << (8 - shift_count)) & 0xff)
    
  return ror_flag  

# 함수로 구하고 다시 숫자에서 문자열로 변경
res_flag_list = xor_ror_trans(row_flag_list)
res_flag_str = "".join(chr(m) for m in res_flag_list)

# 플래그 형태로 출력
print(f"[+]xor_ROI 역산 결과 플래그값: DH{{{res_flag_str}}}")
    
