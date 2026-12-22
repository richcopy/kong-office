#!/usr/bin/env python3
"""2026-12-22 피클·뮤즈 AI 비서 연구소(picklemuse) 원클릭 복붙 페이지 생성.

원본 원고 2편(실제 원문 파일 그대로):
  1) 0-01-picklemuse-1223-news-update.md — 피클 AI 12월 셋째 주 뉴스 5가지
  2) 2-03-picklemuse-1223-money-leaks.md  — 피클 AI로 새는 돈 막기

원본 md의 [소제목]/[강조]/[핵심] 표시를 문단별 서식으로 옮긴다.
  H -> <span style="font-size:24px;color:#0078cb;"><b>…</b></span>
  P -> <span style="font-size:19px;color:#0078cb;"><b>…</b></span>
  R -> <span style="font-size:19px;color:#e53935;"><b>…</b></span>
  B -> 일반 문단 <span style="font-size:19px;">…</span>
       (줄 안에 [강조]/[핵심] 마커가 있으면 그 뒤 문장도 19px + 색 + 굵게 인라인 서식)
문단 사이(그리고 마지막 문단 뒤)에는 <p><br></p> 빈 줄 1줄.
[운영진 메모 — 업로드하지 않음] 이하와 상단 업로드 안내는 넣지 않는다.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "pv" / "2026-12-22-picklemuse.html"
TEMPLATE = REPO / "scripts" / "copy_2026_12_22_picklemuse_template.html"

SRC_DIR = ROOT / "memory/clones/1894b4c8-4hokongi3/pickle/2026-12-18-2052/received"
SRC_NEWS = SRC_DIR / "0-01-picklemuse-1223-news-update.md"
SRC_MONEY = SRC_DIR / "2-03-picklemuse-1223-money-leaks.md"

TAG_RE = re.compile(r"^\[(소제목|강조|핵심): [^\]]+\]\s?")
INLINE_RE = re.compile(r"\[(강조|핵심): [^\]]+\]\s?")

BODY_PX = 19
HEAD_PX = 24


def parse_source(md_path: Path) -> tuple[str, list[str], str]:
    """[제목] / [본문] / [태그]만 꺼낸다. 운영진 메모는 버린다."""
    lines = md_path.read_text(encoding="utf-8").split("\n")

    def marker_index(marker: str) -> int:
        return next(i for i, l in enumerate(lines) if l.strip() == marker)

    ti = marker_index("[제목]")
    title = next(l.strip() for l in lines[ti + 1:] if l.strip() and not l.startswith("─"))

    bi = marker_index("[본문]")
    body: list[str] = []
    for l in lines[bi + 1:]:
        s = l.strip()
        if s.startswith("─") or s == "[태그]" or s.startswith("[운영진"):
            break
        body.append(l)
    while body and not body[-1].strip():
        body.pop()

    gi = marker_index("[태그]")
    tags = next(l.strip() for l in lines[gi + 1:] if l.strip() and not l.startswith("─"))
    return title, body, tags


def inline_b_line(line: str) -> str:
    m = INLINE_RE.search(line)
    if not m:
        assert "[강조:" not in line and "[핵심:" not in line, f"남은 태그: {line[:80]}"
        return f'<span style="font-size:{BODY_PX}px;">{html.escape(line, quote=False)}</span>'
    before = line[:m.start()]
    after = line[m.end():]
    color = "#0078cb" if m.group(1) == "강조" else "#e53935"
    assert not INLINE_RE.search(after), f"인라인 마커가 한 줄에 2개: {line[:80]}"
    before_html = (f'<span style="font-size:{BODY_PX}px;">{html.escape(before, quote=False)}</span>'
                   if before else "")
    return (before_html
            + f'<span style="font-size:{BODY_PX}px;color:{color};"><b>'
            + html.escape(after, quote=False) + "</b></span>")


def group_blocks(body_lines: list[str]) -> list[list[str]]:
    groups: list[list[str]] = []
    cur: list[str] = []

    def flush() -> None:
        nonlocal cur
        if cur:
            groups.append(cur)
            cur = []

    for l in body_lines:
        if not l.strip():
            flush()
            continue
        m = TAG_RE.match(l)
        if m and m.group(1) == "소제목":
            flush()
            groups.append([l])
        elif m:
            flush()
            cur = [l]
        else:
            cur.append(l)
    flush()
    return groups


def build_blocks(body: list[str], label: str) -> list[dict]:
    blocks: list[dict] = []
    for p in group_blocks(body):
        first = p[0]
        m = TAG_RE.match(first)
        if m:
            kind = {"소제목": "H", "강조": "P", "핵심": "R"}[m.group(1)]
            stripped = [first[m.end():]] + p[1:]
            if kind == "H":
                assert len(stripped) == 1, f"[{label}] 소제목이 여러 줄: {stripped[:2]}"
            else:
                assert not any(TAG_RE.match(x) for x in p[1:]), f"[{label}] 블록 안 중복 태그"
            blocks.append({"t": kind, "lines": stripped})
        else:
            blocks.append({"t": "B", "lines": p})
    return blocks


def inline_html(style: str, line: str) -> str:
    e = html.escape(line, quote=False)
    if style == "H":
        return f'<span style="font-size:{HEAD_PX}px;color:#0078cb;"><b>{e}</b></span>'
    if style == "P":
        return f'<span style="font-size:{BODY_PX}px;color:#0078cb;"><b>{e}</b></span>'
    if style == "R":
        return f'<span style="font-size:{BODY_PX}px;color:#e53935;"><b>{e}</b></span>'
    return inline_b_line(line)


def block_html(b: dict) -> str:
    t = b["t"]
    if t in ("P", "R"):
        color = "#0078cb" if t == "P" else "#e53935"
        joined = "<br>".join(html.escape(line, quote=False) for line in b["lines"])
        inner = f'<span style="font-size:{BODY_PX}px;color:{color};"><b>{joined}</b></span>'
    elif t == "H":
        inner = inline_html("H", b["lines"][0])
    else:
        inner = "<br>".join(inline_html("B", line) for line in b["lines"])
    return f"<p>{inner}</p>"


def blocks_html(blocks: list[dict]) -> str:
    out: list[str] = []
    for b in blocks:
        out.append(block_html(b))
        out.append("<p><br></p>")
    return "\n".join(out)


def blocks_plain(blocks: list[dict]) -> str:
    parts = ["\n".join(INLINE_RE.sub("", line) for line in b["lines"]) for b in blocks]
    return "\n\n".join(parts)


def main() -> int:
    news_title, news_body, news_tags = parse_source(SRC_NEWS)
    money_title, money_body, money_tags = parse_source(SRC_MONEY)

    expected = {
        "news": "피클 AI 12월 셋째 주 뉴스 5가지 — 포피 합류부터 DAU 150만·미니앱 60만 개까지",
        "money": "피클 AI로 새는 돈 막기 — 숨은 구독료·약정·환불 맡기는 법 5단계",
    }
    assert news_title == expected["news"], news_title
    assert money_title == expected["money"], money_title

    articles = [
        {
            "id": "picklemuse-news-1223",
            "n": "1",
            "cafe": "피클 · 뮤즈 AI 비서 연구소",
            "cafeHost": "cafe.naver.com/picklemuse",
            "cafeUrl": "https://cafe.naver.com/picklemuse",
            "board": "AI 비서 실전 꿀팁 & 프롬프트📚",
            "visibility": "12/23(수) 발행용",
            "title": news_title,
            "tags": news_tags,
            "blocks": build_blocks(news_body, "news"),
        },
        {
            "id": "picklemuse-money-1223",
            "n": "2",
            "cafe": "피클 · 뮤즈 AI 비서 연구소",
            "cafeHost": "cafe.naver.com/picklemuse",
            "cafeUrl": "https://cafe.naver.com/picklemuse",
            "board": "AI 비서 실전 꿀팁 & 프롬프트📚",
            "visibility": "12/23(수) 발행용",
            "title": money_title,
            "tags": money_tags,
            "blocks": build_blocks(money_body, "money"),
        },
    ]

    for art in articles:
        art["html"] = blocks_html(art["blocks"])
        art["plain"] = blocks_plain(art["blocks"])
        h = art["html"]
        assert "[소제목" not in h and "[강조" not in h and "[핵심" not in h, f"{art['id']} 태그 잔존"
        assert "운영진" not in h and "운영진" not in art["plain"], f"{art['id']} 운영진 메모 잔존"
        assert "&lt;" not in art["plain"] and "&gt;" not in art["plain"]
        for tag in ("[소제목", "[강조", "[핵심"):
            assert tag not in art["plain"], f"{art['id']} plain 태그 잔존"
        ps = re.findall(r"<p>(.*?)</p>", h, re.S)
        blanks = [p for p in ps if p.strip() == "<br>"]
        nonempty = [p for p in ps if p.strip() and p.strip() != "<br>"]
        assert len(nonempty) == len(art["blocks"]), f"{art['id']} 문단 수 불일치"
        missing = [p for p in nonempty if "font-size:" not in p]
        assert not missing, f"{art['id']} 글자 크기 누락 문단: {missing[:1]}"
        assert all(("font-size:19px" in p) or ("font-size:24px" in p) for p in nonempty), \
            f"{art['id']} 허용 밖 글자 크기"
        assert len(blanks) == len(nonempty), f"{art['id']} 빈 줄 수 불일치"
        # plain은 블록 사이 빈 줄 1줄씩
        assert art["plain"].count("\n\n") == len(art["blocks"]) - 1, f"{art['id']} plain 빈 줄"

    cards = []
    for art in articles:
        cards.append(f'''
  <section class="art" id="art-{art["id"]}" aria-labelledby="ttl-{art["id"]}">
    <div class="art-head">
      <span class="num">{art["n"]}</span>
      <span class="cafe">{html.escape(art["cafe"])}</span>
      <span class="host">{html.escape(art["cafeHost"])}</span>
    </div>

    <div class="board-row">
      <span class="board-label">게시판</span>
      <strong class="board-name">{html.escape(art["board"])}</strong>
      <span class="vis">{html.escape(art["visibility"])}</span>
    </div>

    <div class="title-row">
      <p class="title-text" id="ttl-{art["id"]}">{html.escape(art["title"])}</p>
      <button class="btn btn-copy" type="button" data-copy="title" data-art="{art["id"]}">📋 제목 복사</button>
    </div>

    <div class="actions">
      <button class="btn btn-primary btn-big" type="button" data-copy="body" data-art="{art["id"]}">✨ 본문 복사 (서식 포함)</button>
      <button class="btn btn-big" type="button" data-copy="plain" data-art="{art["id"]}">📝 본문 복사 (순수 텍스트)</button>
      <button class="btn btn-copy" type="button" data-copy="tags" data-art="{art["id"]}">🏷️ 태그 복사</button>
    </div>

    <p class="hint">본문 버튼을 누르면 <strong>본문 19px</strong> · <strong>소제목 24px 굵게 파랑(#0078cb)</strong> · <strong style="color:#0078cb">강조 파랑 굵게</strong> · <strong style="color:#e53935">주의 빨강(#e53935) 굵게</strong> · 문단 사이 빈 줄 1줄이 그대로 담겨요. <strong>순수 텍스트</strong> 버튼은 메타 태그와 서식을 뺀 글자만 담아요. 카페 본문 칸에 <kbd>Ctrl</kbd>+<kbd>V</kbd> 하세요.</p>

    <div class="tags-row">
      <span class="tags-label">🔎 참고 키워드</span>
      <span class="tags-text">{html.escape(art["tags"])}</span>
    </div>

    <details class="preview">
      <summary>👁 본문 미리보기 (서식 그대로 보기)</summary>
      <div class="pv-body">{art["html"]}</div>
    </details>

    <div class="rich-src" id="richsrc-{art["id"]}" aria-hidden="true">{art["html"]}</div>
  </section>''')

    payload = {
        "date": "2026-12-22",
        "slot": "picklemuse",
        "articles": [{k: a[k] for k in ("id", "n", "cafe", "cafeHost", "cafeUrl", "board",
                                         "visibility", "title", "tags", "html", "plain")}
                     for a in articles],
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    template = TEMPLATE.read_text(encoding="utf-8")
    page = template.replace("<!--CARDS-->", "".join(cards)).replace("/*__DATA__*/", data_json)
    OUT.write_text(page, encoding="utf-8")

    for art in articles:
        h = art["html"]
        print(f"[{art['id']}] blocks={len(art['blocks'])} "
              f"H24={h.count('font-size:24px;color:#0078cb;')} "
              f"BODY19_spans={h.count('font-size:19px;')} "
              f"강조파랑={h.count('font-size:19px;color:#0078cb;')} "
              f"핵심빨강={h.count('font-size:19px;color:#e53935;')}")
        print(f"   title={art['title']}")
        print(f"   paragraphs(p)={h.count('<p>')} blanks={h.count('<p><br></p>')} plain_chars={len(art['plain'])}")
    print("wrote", OUT, OUT.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
