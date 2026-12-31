import re

def X(I, F):
    return {i + f for i in I for f in F}
sp = str.split

def mandarin():
    a = sp('ㄚ ㄛ ㄜ ㄝ ㄞ ㄟ ㄠ ㄡ ㄢ ㄣ ㄤ ㄥ')
    i = sp('ㄧ ㄧㄚ ㄧㄛ ㄧㄝ ㄧㄞ ㄧㄠ ㄧㄡ ㄧㄢ ㄧㄣ ㄧㄤ ㄧㄥ')
    u = sp('ㄨ ㄨㄚ ㄨㄛ ㄨㄞ ㄨㄟ ㄨㄢ ㄨㄣ ㄨㄤ ㄨㄥ')
    y = sp('ㄩ ㄩㄝ ㄩㄢ ㄩㄣ ㄩㄥ')
    S = X('ㄅㄆㄇㄈ', a + i + ['ㄨ', 'ㄨㄥ']) | X('ㄉㄊㄋㄌ', a + i + u + y) | X('ㄍㄎㄏ', a + u) | X('ㄐㄑㄒ', i + y) | X('ㄓㄔㄕㄖㄗㄘㄙ', [''] + a + u) | set(a + i + u + y + ['ㄦ'])
    return (S, X('ㄪ', a + i) | X('ㄫ', a + u + i) | X('ㄬ', i + y))

def laoguoyin():
    M, o = mandarin()
    i = sp('ㄧ ㄧㄚ ㄧㄛ ㄧㄝ ㄧㄞ ㄧㄠ ㄧㄡ ㄧㄢ ㄧㄣ ㄧㄤ ㄧㄥ')
    y = sp('ㄩ ㄩㄛ ㄩㄝ ㄩㄢ ㄩㄣ ㄩㄥ')
    return (o | X('ㄗㄘㄙ', i + y) | X('ㄉㄊㄋㄌㄐㄑㄒㄬ', ['ㄩㄛ']) | {'ㄩㄛ'}) - M

def hokkien():
    o = sp('ㄚ ㆤ ㆦ ㄜ ㄨ ㄞ ㄠ ㄨㄚ ㄨㆤ ㄨㄧ ㄨㄞ ㆨ')
    oi = sp('ㄧ ㄧㄚ ㄧㄜ ㄧㄨ ㄧㄠ')
    n = sp('ㆩ ㆥ ㆧ ㆮ ㆯ ㄨㆩ ㄨㆥ ㄨㆪ ㄨㆮ')
    ni = sp('ㆪ ㄧㆩ ㄧㆫ ㄧㆯ ㄧㆧ')
    c = sp('ㆰ ㆱ ㄢ ㄨㄢ ㄨㄣ ㆨㄣ ㄤ ㆲ ㄨㄤ')
    ci = sp('ㄧㆬ ㄧㆰ ㄧㄣ ㄧㄢ ㄧㄥ ㄧㄤ ㄧㆲ')
    p = sp('ㄚㆴ ㆦㆴ ㄚㆵ ㄨㄚㆵ ㄨㆵ ㆨㆵ ㄚㆻ ㆦㆻ ㄨㄚㆻ')
    pi = sp('ㄧㆴ ㄧㄚㆴ ㄧㆵ ㄧㄚㆵ ㄧㆻ ㄧㄚㆻ ㄧㆦㆻ')
    h = lambda L: L + [x + 'ㆷ' for x in L]
    syl = h(['ㆬ', 'ㆭ'])
    A = h(o) + c + p
    Ai = h(oi) + ci + pi
    N = h(n)
    Ni = h(ni)
    return X('ㄅㄆㄉㄊㄍㄎㄏ', A + Ai + N + Ni + syl) | X('ㆠㄌㆣ', A + Ai) | X('ㄇㄋㄫ', h(o) + h(oi) + ['ㆭ', 'ㆭㆷ']) | X('ㄗㄘㄙ', A + N + syl) | X('ㆡ', A) | X('ㄐㄑㄒ', Ai + Ni) | X('ㆢ', Ai) | set(A + Ai + N + Ni + syl)
CF = sp('ㄚ ㄞ ㄠ ㄚㄇ ㄢ ㄤ ㄚㄆ ㄚㄊ ㄚㄎ ㄟ ㄡ ㆿㄇ ㄣ ㄥ ㆿㄆ ㆿㄊ ㆿㄎ ㄝ ㄝㄧ ㄝㄨ ㄝㄇ ㄝㄋ ㄝㄫ ㄝㄆ ㄝㄊ ㄝㄎ ㆾ ㆾㄧ ㆾㄋ ㆾㄫ ㆾㄊ ㆾㄎ ㄛ ㄛㄧ ㄛㄨ ㄛㄋ ㄛㄫ ㄛㄊ ㄛㄎ ㄧ ㄧㄨ ㄧㄇ ㄧㄋ ㄧㄫ ㄧㄆ ㄧㄊ ㄧㄎ ㄨ ㄨㄧ ㄨㄋ ㄨㄫ ㄨㄊ ㄨㄎ ㄩ ㄩㄋ ㄩㄊ')

def cantonese():
    nou = [f for f in CF if f[0] not in 'ㄧㄨㄩ']
    return X('ㄅㄆㄇㄈㄉㄊㄋㄌㄍㄎㄫㄏㄐㄑㄒ', CF) | X('ㆼㆽ', [f for f in nou if f[0] != 'ㆾ'] + sp('ㄧ ㄧㄫ ㄧㄎ')) | X('ㄧㄨ', nou) | X('ㄧ', sp('ㄨㄫ ㄨㄎ')) | set(CF) | {'ㄇ', 'ㄫ', 'ㄏㄇ', 'ㄏㄫ'}
HF = sp('ㄭ ㄧ ㄝ ㄚ ㄛ ㄨ ㄧㄝ ㄝㄨ ㄧㄝㄨ ㄧㄚ ㄨㄚ ㄞ ㄧㄞ ㄨㄞ ㄠ ㄧㄠ ㄧㄛ ㄛㄧ ㄧㄛㄧ ㄧㄨ ㄨㄧ ㄧㄨㄧ ㄨㄝ ㄭㄇ ㄧㄇ ㄝㄇ ㄧㄝㄇ ㄚㄇ ㄧㄚㄇ ㄭㄋ ㄧㄣ ㄝㄣ ㄧㄢ ㄨㄝㄣ ㄢ ㄨㄢ ㄛㄣ ㄧㄛㄣ ㄨㄣ ㄧㄨㄣ ㄤ ㄧㄤ ㄨㄤ ㄛㄥ ㄧㄛㄥ ㄨㄥ ㄧㄨㄥ ㄜ ㄭㄅ ㄧㄅ ㄝㄅ ㄧㄝㄅ ㄚㄅ ㄧㄚㄅ ㄭㄉ ㄧㄉ ㄝㄉ ㄧㄝㄉ ㄨㄝㄉ ㄚㄉ ㄧㄚㄉ ㄨㄚㄉ ㄛㄉ ㄧㄛㄉ ㄨㄉ ㄧㄨㄉ ㄚㄍ ㄧㄚㄍ ㄨㄚㄍ ㄛㄍ ㄧㄛㄍ ㄨㄍ ㄧㄨㄍ')

def hakka():
    F = [f for f in HF if f[0] != 'ㄭ']
    Z = [f for f in HF if f[0] == 'ㄭ']
    i = [f for f in F if f[0] == 'ㄧ']
    o = [f for f in F if f[0] != 'ㄧ']
    w = [f for f in o if re.match('ㄨ[ㄚㄞㄝㄢㄤ]', f)]
    now = [f for f in o if f not in w]
    lab = [f for f in i if f not in ('ㄧㄨㄧ',)]
    return X('ㄅㄆㄇㄈㄪ', now + lab) | X('ㄉㄊㄋㄌ', now + i) | X('ㄍㄎㄫㄏ', F) | X('ㄐㄑㄒ', i) | X('ㄗㄘㄙ', now + i + Z) | X('ㄓㄔㄕㄖ', now + i) | set(F) | {'ㄇ', 'ㄋ', 'ㄫ', 'ㄏㄇ', 'ㄏㄋ'}
