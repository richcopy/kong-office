#!/usr/bin/env python3
"""2026-12-24 피클·뮤즈 AI 비서 연구소(picklemuse) 원클릭 복붙 페이지 생성.

원본 원고 3편(4콩이 12/24~25 크리스마스 연휴분 패키지, 문장 그대로):
  1) 01-picklemuse-1224-news-update.md      — 피클 AI 12월 넷째 주 뉴스 5가지
  2) 03-picklemuse-1224-holiday-5tasks.md   — 크리스마스 연휴, 피클 AI가 대신 해 주는 일 5가지
  3) 04-picklemuse-1224-miniapp-store.md    — 피클 AI 미니앱 스토어 써 보는 순서

원본 md의 [소제목]/[강조]/[핵심] 표시를 문단별 서식으로 옮긴다.
  H -> <span style="font-size:24px;color:#0078cb;"><b>…</b></span>
  P -> <span style="font-size:19px;color:#0078cb;"><b>…</b></span>
  R -> <span style="font-size:19px;color:#e53935;"><b>…</b></span>
  B -> 일반 문단 <span style="font-size:19px;">…</span>
       (줄 안에 [강조]/[핵심] 마커가 있으면 그 뒤 문장도 19px + 색 + 굵게 인라인 서식)
문단 사이(그리고 마지막 문단 뒤)에는 <p><br></p> 빈 줄 1줄.
[운영진 메모 — 업로드하지 않음] 이하와 상단 업로드 안내는 넣지 않는다.
검색 키워드(AI비서·피클·뮤즈·AI자동화)를 소제목 5곳에 자연스럽게 보강한다.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "pv" / "2026-12-24-picklemuse.html"
TEMPLATE = REPO / "scripts" / "copy_2026_12_24_picklemuse_template.html"

SRC_DIR = ROOT / "work/picklemuse-1224-pack"
ASSET_DIR = "assets/2026-12-24-picklemuse"

TAG_RE = re.compile(r"^\[(소제목|강조|핵심): [^\]]+\]\s?")
INLINE_RE = re.compile(r"\[(강조|핵심): [^\]]+\]\s?")

BODY_PX = 19
HEAD_PX = 24

# 소제목 SEO 키워드만 자연스럽게 보강 (본문 문장은 원본 그대로)
HEAD_FIX = {
    "01-picklemuse-1224-news-update.md": [
        ("4. 12월 21일 — 미니앱 스토어가 앱 메뉴에 열렸습니다",
         "4. 12월 21일 — 피클 AI 미니앱 스토어가 앱 메뉴에 열렸습니다"),
        ("이번 주 소식이 내 피클 사용에 주는 의미",
         "이번 주 피클 AI 뉴스가 내 AI비서 사용에 주는 의미"),
    ],
    "03-picklemuse-1224-holiday-5tasks.md": [
        ("피클 AI 사용법 — 부탁 문장에 꼭 넣을 3가지",
         "AI비서 피클 사용법 — 부탁 문장에 꼭 넣을 3가지"),
    ],
    "04-picklemuse-1224-miniapp-store.md": [
        ("1. 스토어 들어가는 곳과 첫 화면",
         "1. 피클 AI 스토어 들어가는 곳과 첫 화면"),
        ("피클 AI 사용법 — 미니앱을 더 잘 만드는 팁",
         "AI비서 피클 사용법 — AI자동화 미니앱을 더 잘 만드는 팁"),
    ],
}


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


def apply_head_fix(name: str, body: list[str]) -> list[str]:
    out = []
    used = set()
    for l in body:
        s = l.strip()
        if s.startswith("[소제목"):
            for old, new in HEAD_FIX.get(name, []):
                if s == f"[소제목: 크게/볼드] {old}":
                    s = f"[소제목: 크게/볼드] {new}"
                    used.add(old)
                    break
        out.append(s)
    missing = [old for old, _ in HEAD_FIX.get(name, []) if old not in used]
    assert not missing, f"{name} 소제목 보강 대상 누락: {missing}"
    return out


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
    specs = [
        {
            "file": "01-picklemuse-1224-news-update.md",
            "id": "picklemuse-news-1224",
            "n": "1",
            "board": "AI 비서 실전 꿀팁 & 프롬프트📚",
            "visibility": "12/24(목) 발행용",
            "img": f"{ASSET_DIR}/card-1.png",
            "imgName": "피클뮤즈-12월넷째주뉴스-대표-2026-12-24.png",
            "imgAlt": "대표 카드 이미지 — 피클 AI 12월 넷째 주 뉴스 5가지: 980억 투자 유치·통신사 협약·미니앱 스토어",
            "expected": "피클 AI 12월 넷째 주 뉴스 5가지 — 980억 투자 유치·KT·LG유플러스 협약·미니앱 스토어까지",
        },
        {
            "file": "03-picklemuse-1224-holiday-5tasks.md",
            "id": "picklemuse-holiday-1224",
            "n": "2",
            "board": "AI 비서 실전 꿀팁 & 프롬프트📚",
            "visibility": "12/24(목) 발행용",
            "img": f"{ASSET_DIR}/card-2.png",
            "imgName": "피클뮤즈-크리스마스연휴-5가지-대표-2026-12-24.png",
            "imgAlt": "대표 카드 이미지 — 크리스마스 연휴, 피클 AI가 대신 해 주는 일 5가지: 택배·예약·반품·장보기·연휴 뒤 정리",
            "expected": "크리스마스 연휴, 피클 AI가 대신 해 주는 일 5가지 — 택배·예약·반품·장보기·연휴 뒤 정리",
        },
        {
            "file": "04-picklemuse-1224-miniapp-store.md",
            "id": "picklemuse-miniapp-1224",
            "n": "3",
            "board": "AI 비서 실전 꿀팁 & 프롬프트📚",
            "visibility": "12/24(목) 발행용",
            "img": f"{ASSET_DIR}/card-3.png",
            "imgName": "피클뮤즈-미니앱스토어-대표-2026-12-24.png",
            "imgAlt": "대표 카드 이미지 — 피클 AI 미니앱 스토어 써 보는 순서: 인기 미니앱과 내 미니앱 올리기 체크리스트",
            "expected": "피클 AI 미니앱 스토어 써 보는 순서 — 인기 미니앱과 내 미니앱 올리기 체크리스트",
        },
    ]

    articles = []
    for sp in specs:
        title, body, tags = parse_source(SRC_DIR / sp["file"])
        assert title == sp["expected"], (sp["file"], title)
        body = apply_head_fix(sp["file"], body)
        blocks = build_blocks(body, sp["id"])
        art = {
            "id": sp["id"], "n": sp["n"],
            "cafe": "피클 · 뮤즈 AI 비서 연구소",
            "cafeHost": "cafe.naver.com/picklemuse",
            "cafeUrl": "https://cafe.naver.com/picklemuse",
            "board": sp["board"], "visibility": sp["visibility"],
            "title": title, "tags": tags,
            "img": sp["img"], "imgName": sp["imgName"], "imgAlt": sp["imgAlt"],
            "blocks": blocks,
        }
        art["html"] = blocks_html(blocks)
        art["plain"] = blocks_plain(blocks)
        articles.append(art)

    for art in articles:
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
        assert all(("font-size:19px" in p) or ("font-size:24px" in p) for p in nonempty), \
            f"{art['id']} 허용 밖 글자 크기"
        assert len(blanks) == len(nonempty), f"{art['id']} 빈 줄 수 불일치"
        assert art["plain"].count("\n\n") == len(art["blocks"]) - 1, f"{art['id']} plain 빈 줄"
        # 문서 안에 모든 문단이 빈 줄 1줄로 구분되는지(연속 비어있지 않은 <p> 없음) 확인
        seq = ["B" if (p.strip() == "<br>") else "T" for p in ps]
        assert all(not (seq[i] == "T" and seq[i + 1] == "T") for i in range(len(seq) - 1)), \
            f"{art['id']} 빈 줄 누락"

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
      <span class="board-label">추천 게시판</span>
      <strong class="board-name">{html.escape(art["board"])}</strong>
      <span class="vis">{html.escape(art["visibility"])}</span>
    </div>

    <div class="title-row">
      <p class="title-text" id="ttl-{art["id"]}">{html.escape(art["title"])}</p>
      <button class="btn btn-copy" type="button" data-copy="title" data-art="{art["id"]}">📋 제목 복사</button>
    </div>

    <div class="actions">
      <button class="btn btn-primary btn-big" type="button" data-copy="body" data-art="{art["id"]}">📋 본문 서식 그대로 복사</button>
    </div>

    <div class="cover-row">
      <a class="cover-thumb" href="{art["img"]}" target="_blank" rel="noopener" title="대표 카드 이미지 원본 보기">
        <img src="{art["img"]}" alt="{html.escape(art["imgAlt"])}" width="1080" height="720" loading="lazy" decoding="async" />
      </a>
      <div class="cover-info">
        <p class="cover-label">🖼️ 대표 카드 이미지 · 1080×720 PNG</p>
        <p class="cover-name">card-{art["n"]}.png</p>
        <a class="btn btn-img btn-big" href="{art["img"]}" download="{html.escape(art["imgName"])}" data-save-img="{art["id"]}">🖼️ 이미지 바로 저장</a>
        <p class="cover-note">버튼을 누르면 새 탭 없이 바로 PNG 파일로 저장돼요. 카페 글쓰기에서 사진 첨부로 올려 주세요.</p>
      </div>
    </div>

    <p class="hint">본문 버튼을 누르면 <strong>본문 19px</strong> · <strong>소제목 24px 굵게 파랑(#0078cb)</strong> · <strong style="color:#0078cb">강조 파랑 굵게</strong> · <strong style="color:#e53935">주의 빨강(#e53935) 굵게</strong> · 문단 사이 빈 줄 1줄이 그대로 담겨요. 카페 본문 칸에 <kbd>Ctrl</kbd>+<kbd>V</kbd> 하세요.</p>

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
        "date": "2026-12-24",
        "slot": "picklemuse",
        "articles": [{k: a[k] for k in ("id", "n", "cafe", "cafeHost", "cafeUrl", "board",
                                         "visibility", "title", "tags",
                                         "img", "imgName", "imgAlt", "html", "plain")}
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
        print(f"   title={art['title']} ({len(art['title'])}자)")
        print(f"   paragraphs(p)={h.count('<p>')} blanks={h.count('<p><br></p>')} plain_chars={len(art['plain'])}")
    print("wrote", OUT, OUT.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
