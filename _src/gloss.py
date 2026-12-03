# 용어 사전 공용 도구: 용어 목록, 앵커, 본문 자동 링크
import os
import re
import sys

from glossary_data import GLOSS, LINK_KEYS

OUT = sys.argv[1] if len(sys.argv) > 1 else "."

# 같은 말을 다르게 쓰는 경우 (검색용 별칭)
GLOSS_ALIAS = {
    "BP": "비피 로부스타 클론", "Tugusari": "투구사리", "Lini S (S795)": "라인에스 린이에스 s라인 에스795",
    "Sigararutang": "시가라루탕 시가라 우탕", "Kartika": "카르티카", "Typica / Typika": "티피카 티피카종",
    "Kopyol": "코퓰 코피올", "Red Bourbon": "레드 버번 레드부르봉 부르봉 버본",
    "내추럴 (Natural)": "내추럴 내츄럴 natural 건식", "익스텐디드 내추럴 (Extended Natural)": "익스텐디드 익스텐드 롱 내추럴",
    "아나에로빅 (Anaerobic)": "애너로빅 혐기 무산소 anaerobic", "웻헐 / 길링 바사 (Giling Basah)": "웻헐 웻헐링 웨트헐 웨트헐링 웨트 헐 wet hull wet-hulled 길링바사 습식 탈각 세미워시",
    "풀워시 (Full Wash · 워시드)": "풀워시드 풀 워시 워시드 washed 수세식 습식", "신도로 · 숨빙 (Sindoro · Sumbing)": "신도로 숨빙 산",
    "커핑 점수": "커핑 스코어 cupping score sca 점수", "밀도 (g/L)": "밀도 density", "그레이드 G1–G3": "등급 그레이드 grade g1 g2 g3", "핸드픽 (Hand-pick)": "핸드픽 핸드피킹 손으로 골라 선별",
}


def glossary():
    """생두 도감의 '용어 풀이'를 검색에 넣는다: (용어, 앵커, 풀이)"""
    p = f"{OUT}/bean_catalog.html"
    if not os.path.exists(p):
        return []
    src = open(p, encoding="utf-8").read()
    out = []
    for gid, term, d in re.findall(r'<div class="gt" id="(g-\d+)"><b>(.*?)</b>\s*[—-]\s*(.*?)</div>', src, re.S):
        d = re.sub("<[^>]+>", "", d).strip()
        out.append((re.sub("<[^>]+>", "", term).strip(), gid, d))
    return out


TID_FIX = {"커핑 점수": "cupping-score", "인공 수분": "pollination", "밀도 (g/L)": "density", "그레이드 G1–G3": "grade"}


def tid(t):
    """용어 이름으로 고정 앵커를 만든다 (용어 순서가 바뀌어도 링크가 유지되게)"""
    if t in TID_FIX:
        return "t-" + TID_FIX[t]
    m = re.search(r"\(([^)]*)\)", t)
    base = m.group(1) if m else t
    base = base.split("·")[0].split("/")[0]
    slug = re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-")
    return "t-" + (slug or str(abs(hash(t)) % 10000))


def all_terms():
    """(그룹, 용어, 별칭, 풀이, 링크, 앵커) — 용어 사전 + 생두 도감 용어 풀이"""
    out = []
    for g, items in GLOSS:
        for t, al, d, u in items:
            out.append((g, t, al, d, u))
    names = {t for _, t, _, _, _ in out}
    for t, gid, d in glossary():
        if t not in names:
            out.append(("생두 도감 용어", t, GLOSS_ALIAS.get(t, ""), d, f"bean_catalog.html#{gid}"))
    return [(g, t, al, d, u, tid(t)) for (g, t, al, d, u) in out]



_LINKS = None


def _links():
    global _LINKS
    if _LINKS is None:
        anchors = {t: a for _, t, _, _, _, a in all_terms()}
        keys = [(k, anchors[t]) for k, t in LINK_KEYS.items() if t in anchors]
        keys.sort(key=lambda x: -len(x[0]))
        pat = re.compile("|".join((r"(?<![A-Za-z0-9])" + re.escape(k) + r"(?![A-Za-z0-9])") for k, _ in keys))
        _LINKS = (pat, dict(keys))
    return _LINKS


def autolink(html, used, prefix=""):
    """본문 HTML의 용어를 용어 사전으로 연결한다. used: 이 페이지에서 이미 링크한 앵커 (같은 용어는 한 번만)"""
    pat, amap = _links()
    out, in_a = [], 0
    for part in re.split(r"(<[^>]+>)", html):
        if part.startswith("<"):
            if re.match(r"<a[\s>]", part):
                in_a += 1
            elif part.startswith("</a"):
                in_a = max(0, in_a - 1)
            out.append(part)
            continue
        if in_a:
            out.append(part)
            continue
        def rep(m):
            a = amap[m.group(0)]
            if a in used:
                return m.group(0)
            used.add(a)
            return f'<a class="gl-k" href="{prefix}glossary.html#{a}">{m.group(0)}</a>'
        out.append(pat.sub(rep, part))
    return "".join(out)


GL_CSS = """
  a.gl-k{color:inherit;text-decoration:underline dotted;text-decoration-color:#b5651d;text-underline-offset:3px;text-decoration-thickness:1.5px}
  a.gl-k:hover{color:#b5651d}"""
