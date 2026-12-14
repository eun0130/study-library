mails_per_day = 40
in_tok, out_tok = 1800, 350   # 메일 1통 처리(가상)
retry = 0.10                  # 10% 재시도(가상)

daily = mails_per_day * (in_tok + out_tok) * (1 + retry)
print("하루 토큰:", round(daily))
print("한 달(22일) 토큰:", round(daily * 22))
print("입력 비중:", round(in_tok / (in_tok + out_tok), 2))