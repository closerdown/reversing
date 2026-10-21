flag_row_string = '''49 60 67 74 63 67 42 66  80 78 69 69 7B 99 6D 88
68 94 9F 8D 4D A5 9D'''

flag_str = [int(x, 16) for x in flag_row_string.split()]

#(i ^ *(unsigned __int8 *)(a1 + i)) + 2 * i ) 이걸 역산
result = []

print("[*]리스트 변환 중")  
for i in range(len(flag_str)):
  v = (flag_str[i] - 2 * i) & 0xff
  c = v ^ i
  result.append(c)

print(f"[+]변환 성공하여 리스트에 담은 결과 => {result}")
print(f"[+]flag ==> DH{{{bytes(result).decode('ascii')}}}")  
