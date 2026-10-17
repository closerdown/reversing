#역연산이 필요한 값을 flag_row_string에 대입하여 아래와 같이 연산 
flag_row_string = ''''''

flag_str = [int(x, 16) for x in flag_row_string.split()]

#(i ^ *(unsigned __int8 *)(a1 + i)) + 2 * i ) 이걸 역산
result = []

print("[*]리스트 변환 중")  
for i in range(len(flag_str)):
  v = (flag_str[i] - 2 * i) & 0xff
  c = v ^ i
  result.append(c)

print(f"[+]변환 성공하여 리스트에 담은 결과 => {result}")
print(f"[+]flag ==> DH{{{bytes(result)}}}")  
