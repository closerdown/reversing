# custom_encoding - Dreamhack Reversing PoC
#
# [분석]
#   입력 s 를 sub_11A5 가 아래 규칙으로 암호화하여 s1 을 만들고,
#   s1 이 하드코딩된 s2 ("d9xJaU5YpMiK9t71WlG") 와 같으면 flag 파일을 출력한다.
#
#     enc[i] = TABLE[(idx(s[i]) + i + 3) % 62]
#         - idx(c)  : 글자 c 의 TABLE 내 인덱스
#         - i       : 글자 위치 (0부터)
#         - 테이블에 없는 글자는 그대로 둠
#
# [역연산]
#   통과시키려면 s2 를 복호화한 값을 입력하면 된다.
#
#     dec[i] = TABLE[(idx(s2[i]) - i - 3) % 62]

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
