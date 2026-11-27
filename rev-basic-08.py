# 모듈러 역원 연산
# 반복횟수가 21
flag_row = ""  # 본인이 찾아서 계산 
flag_list = list(bytes.fromhex(flag_row))

boundary = "=" * 65

print(boundary)
print(f"[*] 역연산에 필요한 flag리스트 ===> {flag_list}")
print(boundary)

# 모듈러 역연산을 위한 값 구하기(부호없느 정수값 최대 범위인 0 ~ 255까지만)
key = -5
rev_mod = pow(key, -1, 256)

print(f"[+] 역연산을 위한 모듈러값 ===> {rev_mod}")
print(boundary)

flag_val = []

# 모듈러 역연산 수행 
for i in range(len(flag_list)):
  flag_int = flag_list[i] * rev_mod % 256
  flag_val.append(chr(flag_int))


flag_str = "".join(flag_val)
print(f"[+] DH{{{flag_str}}}")
print(boundary)
