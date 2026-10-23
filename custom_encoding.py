cmp_str = "d9xJaU5YpMiK9t71WlG"
dic_str = 'qwertyuiopasdfghjklzxcvbnm0123456789QWERTYUIOPASDFGHJKLZXCVBNM'

length = len(cmp_str)
 
# 코드 보면 19까지 반복해서 s-box 치환 문자열에서 19글자 뽑아냄
def enc_flag(cmp_str, dic_str, length):
  flag = [0] * 19
  
  for i in range(length):
    flag[i] = dic_str[(dic_str.index(cmp_str[i]) - i - 3) % 62]
  
  flag_str ="".join(ch for ch in flag)
  
  return flag_str

dec_str = enc_flag(cmp_str, dic_str, length)
print(f"[+]플래그값을 얻기 위한 입력값 ==> {dec_str}")    
