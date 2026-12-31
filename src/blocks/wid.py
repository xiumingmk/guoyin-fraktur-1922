import man

def width(P):
    b = P.bounds
    return b[2] - b[0]

def goal(s):
    return 0 if len(s) < 2 or s in ('ㄏㄧ', 'ㄬㄧ') else 0 if len(s) == 4 and 'ㄝ' in s else 700 if len(s) == 4 else 800 if s[0] in 'ㄏㄬ' else 720

def fit(f, s):
    P = f(s)
    K = 1.0
    while width(P) < goal(s) and K < 1.39:
        K += 0.1
        man.KX = K
        try:
            P = f(s)
        except Exception:
            print('kept at', round(K - 0.1, 1), s)
            break
        finally:
            man.KX = 1.0
    return P
