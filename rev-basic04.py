row_val ='''24 27 13 C6 C6 13 16 E6  47 F5 26 96 47 F5 46 27
13 26 26 C6 56 F5 C3 C3  F5 E3 E3'''

flag = bytes.fromhex(row_val.replace(" ",""))

print(flag)

def nibble_swap(row_val):
  return ((16 * row_val) | (row_val >> 4)) & 0xff

print(f"[+]변환 중, 니블스왑 복호화")

answer = bytes(nibble_swap(b) for b in flag)

print(f"[*]변환 성공, 확인하세요 => {answer}")
  
  
