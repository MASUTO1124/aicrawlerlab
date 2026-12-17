"""GEO論文（Aggarwalほか、KDD 2024）の Position-Adjusted Word Count を簡易に再現する採点プログラム
文の末尾の [1] [3] を出典番号として読み、回答の前のほうの文ほど重く数える。
日本語は語の区切りが無いため文字数で数える簡易版で、論文の値とは直接比べられない。版どうしの比較に使う。
使い方: python3 -I pawc.py answers.json"""
import math, re, sys, json

def split_sentences(text):
    return [s.strip() for s in re.split(r'(?<=[。.!?])\s*', text) if s.strip()]

def words(s):
    s = re.sub(r'\[\d+\]', '', s)
    return len(s.split()) if re.search(r'[A-Za-z]', s) and ' ' in s else len(s.replace(' ', ''))

def pawc(answer):
    sents = split_sentences(answer)
    n = len(sents)
    total = sum(words(s) for s in sents)
    score = {}
    for pos, s in enumerate(sents):
        cites = [int(c) for c in re.findall(r'\[(\d+)\]', s)]
        if not cites:
            continue
        w = words(s) * math.exp(-pos / n) / len(cites)
        for c in cites:
            score[c] = score.get(c, 0) + w
    return {k: round(100 * v / total, 1) for k, v in sorted(score.items())}

if __name__ == '__main__':
    data = json.load(open(sys.argv[1], encoding='utf-8'))
    for name, ans in data.items():
        print(name, pawc(ans))
