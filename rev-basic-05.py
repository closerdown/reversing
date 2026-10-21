# 두 바이트를 한 바이트로 만들어 주는 암호화를 진행했음으로 flag값을 한 바이트를 다시 두 바이트로 역연산(연쇄 역산)
row_flag = '''AD D8 CB CB 9D 97 CB C4  92 A1 D2 D7 D2 D6 A8 A5
DC C7 AD A3 A1 98 4C 00'''

flag = bytes.fromhex(row_flag.replace(" ",""))

answer = [0] * (len(flag) + 1)

print(f"[+]역산하는 중")
for i in reversed(range(len(flag))):
  answer[i] = (flag[i] - answer[i+1]) & 0xff

print(f"[*]연쇄 역산 결과 ==> flag{{{bytes(answer[::1]).decode('ascii')}}}")
