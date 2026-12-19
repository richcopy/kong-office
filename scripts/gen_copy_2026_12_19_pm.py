#!/usr/bin/env python3
"""2026-12-19 오후 네이버 카페 원클릭 복붙 페이지(pv/copy-2026-12-19-pm.html) 생성.

원본 md(4콩이 원고)의 [소제목]/[강조]/[핵심] 표시를 문단별 서식으로 옮기고,
2026-12-19 근이님 지시(네이버 SEO 강화)에 따라 제목 앞부분·본문 첫 문단·소제목에
검색 핵심 키워드를 자연스럽게 반영한다.
  H -> <span style="font-size:24px;color:#0078cb;"><b>…</b></span>
  P -> <span style="color:#0078cb;"><b>…</b></span>
  R -> <span style="color:#e53935;"><b>…</b></span>
  B -> 일반 문단 (줄 안에 [강조]/[핵심] 마커가 있으면 그 뒤 문장에 인라인 서식)
문단 사이(그리고 마지막 문단 뒤)에는 <p><br></p> 빈 줄 1줄.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "pv" / "copy-2026-12-19-pm.html"

SHODAMA_MD = ROOT / "memory/clones/1894b4c8-4hokongi3/pickle/2026-12-16-1442/received/0-2026-12-16-shodama-ai-seller-6posts.md"
PICKLE_MD = ROOT / "memory/clones/1894b4c8-4hokongi3/pickle/2026-12-16-1447/received/0-2026-12-16-picklemuse-naver-cafe-1219-20-10posts.md"

TAG_RE = re.compile(r"^\[(소제목|강조|핵심): [^\]]+\]\s?")
INLINE_RE = re.compile(r"\[(강조|핵심): [^\]]+\]\s?")


def md_section(md_path: Path, heading_prefix: str, next_prefix: str) -> tuple[str, list[str]]:
    """md에서 한 글의 제목과 본문(줄 목록)을 꺼낸다."""
    lines = md_path.read_text(encoding="utf-8").split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith(heading_prefix))
    end = next(i for i, l in enumerate(lines) if l.startswith(next_prefix) and i > start)
    sec = lines[start:end]
    t = next(i for i, l in enumerate(sec) if l.strip() == "### 제목")
    title = sec[t + 1].strip()
    b = next(i for i, l in enumerate(sec) if l.strip() == "### 본문")
    body: list[str] = []
    for l in sec[b + 1:]:
        if l.strip().startswith("### ") or l.strip() == "---":
            break
        body.append(l)
    while body and not body[-1].strip():
        body.pop()
    return title, body


def apply_edits(text: str, edits: list[tuple[str, str]], label: str) -> str:
    for old, new in edits:
        assert old in text, f"[{label}] 편집 대상 문장을 찾지 못함: {old[:80]!r}"
        text = text.replace(old, new, 1)
    return text


def parse_paragraphs(body: list[str]) -> list[list[str]]:
    paras: list[list[str]] = []
    cur: list[str] = []
    for l in body:
        if not l.strip():
            if cur:
                paras.append(cur)
                cur = []
        else:
            cur.append(l.rstrip())
    if cur:
        paras.append(cur)
    return paras


def inline_b_line(line: str) -> str:
    """일반 문단의 한 줄 — [강조]/[핵심] 인라인 마커 뒤 문장에 서식."""
    m = INLINE_RE.search(line)
    if not m:
        assert "[" + "강조:" not in line and "[" + "핵심:" not in line, f"남은 태그: {line[:80]}"
        return html.escape(line, quote=False)
    before = line[:m.start()]
    after = line[m.end():]
    color = "#0078cb" if m.group(1) == "강조" else "#e53935"
    assert not INLINE_RE.search(after), f"인라인 마커가 한 줄에 2개: {line[:80]}"
    return (html.escape(before, quote=False)
            + f'<span style="color:{color};"><b>{html.escape(after, quote=False)}</b></span>')


def group_blocks(body_lines: list[str]) -> list[list[str]]:
    """소제목 줄은 단독 블록, [강조]/[핵심]으로 시작하는 줄은 새 블록을 열고
    빈 줄이나 다음 태그 줄 전까지 이어 붙인다(다줄 지시문 블록 대응)."""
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
        m = re.match(r"^\[(소제목|강조|핵심): [^\]]+\]", l)
        if m and m.group(1) == "소제목":
            flush()
            groups.append([l])          # 소제목은 무조건 단독 블록
        elif m:
            flush()
            cur = [l]                   # 강조/핵심 블록 시작
        else:
            cur.append(l)
    flush()
    return groups


def build_blocks(body: list[str], edits: list[tuple[str, str]], label: str) -> list[dict]:
    text = apply_edits("\n".join(body), edits, label)
    blocks: list[dict] = []
    for p in group_blocks(text.split("\n")):
        first = p[0]
        m = TAG_RE.match(first)
        if m:
            kind = {"소제목": "H", "강조": "P", "핵심": "R"}[m.group(1)]
            stripped = [first[m.end():]] + p[1:]
            if kind == "H":
                assert len(stripped) == 1, f"소제목이 여러 줄: {stripped[:2]}"
                blocks.append({"t": "H", "lines": stripped})
            else:
                assert not any(TAG_RE.match(x) for x in p[1:]), "블록 안 중복 태그"
                blocks.append({"t": kind, "lines": stripped})
        else:
            blocks.append({"t": "B", "lines": p})
    return blocks


def inline_html(style: str, line: str, is_block: bool) -> str:
    e = html.escape(line, quote=False)
    if style == "H":
        return f'<span style="font-size:24px;color:#0078cb;"><b>{e}</b></span>'
    if style == "P":
        return f'<span style="color:#0078cb;"><b>{e}</b></span>'
    if style == "R":
        return f'<span style="color:#e53935;"><b>{e}</b></span>'
    return inline_b_line(line)


def blocks_html(blocks: list[dict]) -> str:
    out: list[str] = []
    for b in blocks:
        t = b["t"]
        if t in ("P", "R"):
            # 다줄 지시문 블록은 한 span으로 통째로 감싼다(기존 12-17 페이지와 동일)
            color = "#0078cb" if t == "P" else "#e53935"
            joined = "<br>".join(html.escape(line, quote=False) for line in b["lines"])
            inner = f'<span style="color:{color};"><b>{joined}</b></span>'
        elif t == "H":
            inner = inline_html("H", b["lines"][0], True)
        else:
            inner = "<br>".join(inline_html("B", line, False) for line in b["lines"])
        out.append(f"<p>{inner}</p>")
        out.append("<p><br></p>")
    return "\n".join(out)


def blocks_plain(blocks: list[dict]) -> str:
    return "\n\n".join("\n".join(b["lines"]) for b in blocks)


# ── SEO 편집 (2026-12-19 근이님 지시: 제목 앞부분·본문 첫 문단·소제목에 검색 핵심 키워드) ──

SHODAMA_TITLE = (
    "[수강생 노트 ②] CS 편 — 문의 분류·답장·리뷰 요약까지, 그대로 복사하는 지시문 7개",
    "[수강생 노트 ②] 쇼핑몰 CS 응대 자동화 — 문의 분류·답장·리뷰 요약, 그대로 복사하는 AI 지시문 7개",
)
SHODAMA_EDITS = [
    ("CS는 시간이 많이 드는 일이 아니라, '매번 새로 써야 하는 일'이라서 힘든 거예요.",
     "쇼핑몰 CS 응대가 힘든 건 시간이 많이 드는 일이 아니라, '매번 새로 써야 하는 일'이기 때문이에요."),
    ("문의 유형은 다섯 가지 안쪽인데 답장은 매번 새로 써야 하니까요.",
     "스마트스토어·사입 셀러의 문의 유형은 다섯 가지 안쪽인데 답장은 매번 새로 써야 하니까요."),
    ("아래 지시문 7개는 문의 분류부터 답장 초안, 리뷰 요약까지 바로 복사해서 쓰는 것들입니다.",
     "아래 AI 지시문 7개는 쇼핑몰 CS 자동화를 위해 문의 분류부터 답장 초안, 리뷰 요약까지 바로 복사해서 쓰는 것들입니다."),
    ("[소제목: 크게/볼드] 먼저 지킬 원칙 3가지",
     "[소제목: 크게/볼드] 쇼핑몰 CS 자동화 전에 먼저 지킬 원칙 3가지"),
    ("[소제목: 크게/볼드] ① 문의 분류·우선순위 지시문",
     "[소제목: 크게/볼드] ① 쇼핑몰 CS 문의 분류·우선순위 지시문"),
    ("[소제목: 크게/볼드] ② 배송 지연 답장 지시문",
     "[소제목: 크게/볼드] ② 배송 지연 CS 답장 지시문"),
    ("[소제목: 크게/볼드] ③ 파손·오배송 답장 지시문",
     "[소제목: 크게/볼드] ③ 파손·오배송 CS 답장 지시문"),
    ("[소제목: 크게/볼드] ④ 교환·반품 정책 안내문 지시문",
     "[소제목: 크게/볼드] ④ 교환·반품 안내문 지시문 — 쇼핑몰 CS 정책"),
    ("[소제목: 크게/볼드] ⑤ 리뷰·문의 50건 요약 지시문",
     "[소제목: 크게/볼드] ⑤ 리뷰·문의 50건 요약 지시문 — 불만·칭찬 TOP 3"),
    ("[소제목: 크게/볼드] ⑥ 답장 톤 다듬기 지시문",
     "[소제목: 크게/볼드] ⑥ CS 답장 톤 다듬기 지시문"),
    ("[소제목: 크게/볼드] ⑦ 추가 확인이 필요한 클레임 판별 지시문",
     "[소제목: 크게/볼드] ⑦ 클레임 판별 지시문 — 내가 직접 확인할 CS 문의"),
    ("[소제목: 크게/볼드] 자동화 팁 — CS 시간을 줄이는 4가지",
     "[소제목: 크게/볼드] 쇼핑몰 CS 자동화 팁 — 응대 시간을 줄이는 4가지"),
]

PICKLE_COMPANY_TITLE = (
    "피클 AI 회사·대표 총정리 — '피클 코리아' 설립부터 12월 최신 소식까지",
    "피클 AI 회사·대표 총정리 — '피클 코리아' 설립부터 12월 최신 소식·피클 플러스까지",
)
PICKLE_COMPANY_EDITS = [
    ("‘피클 ai 회사’는 어디이고 ‘피클 대표’는 누구인지 궁금해서 검색하셨다면, 이 글이 한 번에 정리해 드립니다. ‘ai비서 피클’, ‘피클 뮤즈’ 같은 검색어로 들어오신 분들도 많더라고요. 2026년 12월 16일까지 공개된 언론 보도만 모아, 피클 AI 회사의 정체와 12월 최신 소식을 시간 순으로 정리했습니다.",
     "‘피클 ai 회사’는 어디이고 ‘피클 대표’는 누구인지 궁금해서 검색하셨다면, 이 글이 한 번에 정리해 드립니다. ‘ai비서 피클’, ‘피클 뮤즈’, ‘피클 앱’ 같은 검색어로 들어오신 분들도 많더라고요. 2026년 12월 16일까지 공개된 언론 보도만 모아, 피클 AI 회사와 피클 앱의 정체, 12월 최신 소식을 시간 순으로 정리했습니다."),
    ("[소제목: 크게/볼드] 한 줄 요약 — 한국인 6명이 만든 실리콘밸리 스타트업",
     "[소제목: 크게/볼드] 피클 AI 회사 한 줄 요약 — 한국인 6명이 만든 실리콘밸리 스타트업"),
    ("[소제목: 크게/볼드] 2026년 12월, 숫자로 보는 피클",
     "[소제목: 크게/볼드] 2026년 12월, 숫자로 보는 피클 앱"),
    ("[소제목: 크게/볼드] 12월에 달라진 것 4가지",
     "[소제목: 크게/볼드] 12월에 달라진 피클 AI 4가지 — PC 버전·미니앱·피클 플러스"),
    ("[소제목: 크게/볼드] 회사의 방향 — 하드웨어에서 AI 비서로",
     "[소제목: 크게/볼드] 피클 대표가 밝힌 회사의 방향 — 하드웨어에서 AI 비서로"),
]

PICKLE_CALL_TITLE = (
    "피클 AI 전화 대행 사용법 — 예약·문의 전화 맡기는 법과 꼭 알아 둘 주의사항",
    "피클 AI 전화 대행 사용법 — 예약·문의 전화 맡기는 법과 꼭 알아 둘 주의사항",
)
PICKLE_CALL_EDITS = [
    ("피클 AI의 대표 기능이 '대신 전화 걸기'예요. 'ai비서 피클'을 찾는 분들이 가장 궁금해하는 기능이기도 하고요. '피클 뮤즈'를 비교할 때 가장 크게 갈리는 지점도 바로 이 전화 기능이에요. 공개 도움말과 사용 후기, 보도를 바탕으로 전화 대행을 맡기는 순서와 잘 되는 일, 주의사항을 정리했습니다.",
     "피클 AI의 대표 기능이 '대신 전화 걸기', 즉 피클 AI 전화 대행이에요. 'ai비서 피클'을 찾는 분들이 가장 궁금해하는 기능이기도 하고요. '피클 뮤즈'를 비교할 때 가장 크게 갈리는 지점도 바로 이 전화 기능이에요. 공개 도움말과 사용 후기, 보도를 바탕으로 피클 AI 전화 대행을 맡기는 순서와 잘 되는 일, 주의사항을 정리했습니다."),
    ("[소제목: 크게/볼드] 맡기는 순서 5단계",
     "[소제목: 크게/볼드] 피클 AI 전화 대행 맡기는 순서 5단계"),
    ("[소제목: 크게/볼드] 부탁 문장에 꼭 넣을 4가지 — '어디에·무엇을·조건·방법'",
     "[소제목: 크게/볼드] 전화 대행 부탁 문장에 꼭 넣을 4가지 — '어디에·무엇을·조건·방법'"),
    ("[소제목: 크게/볼드] 잘 되는 일 vs 막히는 곳",
     "[소제목: 크게/볼드] 전화 대행이 잘 되는 일 vs 막히는 곳 — AI 통화 거절하는 고객센터"),
    ("[소제목: 크게/볼드] 통화 기록·횟수·한도",
     "[소제목: 크게/볼드] 통화 기록·횟수·사용량 한도 — '추가 대화'에서 확인"),
    ("[소제목: 크게/볼드] 전화 대행을 더 잘 쓰는 팁 4가지",
     "[소제목: 크게/볼드] 피클 AI 전화 대행을 더 잘 쓰는 팁 4가지"),
]


def main() -> int:
    sd_title, sd_body = md_section(SHODAMA_MD, "## 5. ", "## 6. ")
    pc_title, pc_body = md_section(PICKLE_MD, "## 1. ", "## 2. ")
    pl_title, pl_body = md_section(PICKLE_MD, "## 5. ", "## 6. ")

    def title_after(title: str, edit: tuple[str, str], label: str) -> str:
        assert title == edit[0], f"[{label}] 제목 원문 불일치: {title!r}"
        return edit[1]

    new_titles = {
        "shodama": title_after(sd_title, SHODAMA_TITLE, "shodama"),
        "picklemuse-company": title_after(pc_title, PICKLE_COMPANY_TITLE, "picklemuse-company"),
        "picklemuse-call": title_after(pl_title, PICKLE_CALL_TITLE, "picklemuse-call"),
    }

    articles = [
        {
            "id": "shodama",
            "n": "1",
            "cafe": "쇼다마 카페",
            "cafeHost": "cafe.naver.com/emshow",
            "cafeUrl": "https://cafe.naver.com/emshow",
            "board": "AI 자동화 실전 노트🅰️",
            "visibility": "수강생 전용 · 멤버공개",
            "title": new_titles["shodama"],
            "tags": "쇼다마, 이맛쇼, 쇼핑몰 CS 응대, CS 자동화, 쇼핑몰자동화, AI 지시문, 스마트스토어, 사입셀러, AI비서",
            "img": "assets/2026-12-19-pm/shodama-student-cs-2026-12-19-pm.png",
            "imgName": "쇼다마-수강생노트-CS응대-2026-12-19.png",
            "imgAlt": "1번 글 대표 카드 이미지 — 쇼핑몰 CS 응대 자동화: 문의 분류·답장·리뷰 요약 AI 지시문 7개",
            "blocks": build_blocks(sd_body, SHODAMA_EDITS, "shodama"),
        },
        {
            "id": "picklemuse-company",
            "n": "2",
            "cafe": "피클 · 뮤즈 카페",
            "cafeHost": "cafe.naver.com/picklemuse",
            "cafeUrl": "https://cafe.naver.com/picklemuse",
            "board": "AI 비서 실전 꿀팁 & 프롬프트📚",
            "visibility": "",
            "title": new_titles["picklemuse-company"],
            "tags": "피클AI, 피클AI회사, 피클대표, 피클코리아, 피클뮤즈, AI비서, 피클앱, ai비서피클, 피클에이전트, 피클플러스",
            "img": "assets/2026-12-19-pm/picklemuse-company-2026-12-19-pm.png",
            "imgName": "피클뮤즈-피클AI회사대표-2026-12-19.png",
            "imgAlt": "2번 글 대표 카드 이미지 — 피클 AI 회사·대표 총정리: 피클 코리아 설립부터 12월 최신 소식까지",
            "blocks": build_blocks(pc_body, PICKLE_COMPANY_EDITS, "picklemuse-company"),
        },
        {
            "id": "picklemuse-call",
            "n": "3",
            "cafe": "피클 · 뮤즈 카페",
            "cafeHost": "cafe.naver.com/picklemuse",
            "cafeUrl": "https://cafe.naver.com/picklemuse",
            "board": "AI 비서 실전 꿀팁 & 프롬프트📚",
            "visibility": "",
            "title": new_titles["picklemuse-call"],
            "tags": "피클AI, 피클전화대행, 피클AI사용법, ai비서피클, 피클앱, AI비서, 피클대표, 피클뮤즈",
            "img": "assets/2026-12-19-pm/picklemuse-call-2026-12-19-pm.png",
            "imgName": "피클뮤즈-전화대행사용법-2026-12-19.png",
            "imgAlt": "3번 글 대표 카드 이미지 — 피클 AI 전화 대행 사용법: 예약·문의 전화 맡기는 법과 주의사항",
            "blocks": build_blocks(pl_body, PICKLE_CALL_EDITS, "picklemuse-call"),
        },
    ]

    for art in articles:
        art["html"] = blocks_html(art["blocks"])
        art["plain"] = blocks_plain(art["blocks"])
        h = art["html"]
        assert "[소제목" not in h and "[강조" not in h and "[핵심" not in h, f"{art['id']} 태그 잔존"
        assert "&lt;" not in art["plain"] and "&gt;" not in art["plain"]

    cards = []
    for art in articles:
        vis = (f' · <span class="vis">{html.escape(art["visibility"])}</span>'
               if art["visibility"] else "")
        cards.append(f'''
  <section class="art" id="art-{art["id"]}" aria-labelledby="ttl-{art["id"]}">
    <div class="art-head">
      <span class="num">{art["n"]}</span>
      <span class="cafe">{html.escape(art["cafe"])}</span>
      <span class="host">{html.escape(art["cafeHost"])}</span>
    </div>

    <div class="board-row">
      <span class="board-label">게시판</span>
      <strong class="board-name">{html.escape(art["board"])}</strong>{vis}
    </div>

    <div class="title-row">
      <p class="title-text" id="ttl-{art["id"]}">{html.escape(art["title"])}</p>
      <button class="btn btn-copy" type="button" data-copy="title" data-art="{art["id"]}">📋 제목 복사</button>
    </div>

    <div class="actions">
      <button class="btn btn-primary btn-big" type="button" data-copy="body" data-art="{art["id"]}">✨ 본문 서식째 복사</button>
    </div>

    <div class="cover-row">
      <a class="cover-thumb" href="{art["img"]}" target="_blank" rel="noopener" title="대표 이미지 원본 보기">
        <img src="{art["img"]}" alt="{html.escape(art["imgAlt"])}" width="1080" height="720" loading="lazy" decoding="async" />
      </a>
      <div class="cover-info">
        <p class="cover-label">🖼️ 대표 카드 이미지 · 1080×720 PNG</p>
        <p class="cover-name">{art["img"].split("/")[-1]}</p>
        <a class="btn btn-img btn-big" href="{art["img"]}" download="{html.escape(art["imgName"])}" data-save-img="{art["id"]}">🖼️ 이미지 바로 저장</a>
        <p class="cover-note">버튼을 누르면 새 탭 없이 바로 PNG 파일로 저장돼요. 카페 글쓰기에서 사진 첨부로 올려 주세요.</p>
      </div>
    </div>
    <p class="hint">본문 버튼을 누르면 <strong>소제목 24px 굵게 파랑(#0078cb)</strong> · <strong style="color:#0078cb">강조 파랑 굵게</strong> · <strong style="color:#e53935">주의 빨강(#e53935) 굵게</strong> · 문단 사이 빈 줄 1줄이 그대로 담겨요. 카페 본문 칸에 <kbd>Ctrl</kbd>+<kbd>V</kbd> 하세요.</p>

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

    data_json = json.dumps({"date": "2026-12-19", "slot": "pm", "articles": articles},
                           ensure_ascii=False).replace("</", "<\\/")

    template = (REPO / "scripts" / "copy_2026_12_19_pm_template.html").read_text(encoding="utf-8")
    page = template.replace("<!--CARDS-->", "".join(cards)).replace("/*__DATA__*/", data_json)
    OUT.write_text(page, encoding="utf-8")

    for art in articles:
        h = art["html"]
        print(f"[{art['id']}] blocks={len(art['blocks'])} "
              f"H={h.count('font-size:24px;color:#0078cb;')} "
              f"P={h.count('color:#0078cb;') - h.count('font-size:24px;color:#0078cb;')} "
              f"R={h.count('color:#e53935;')}")
        print(f"   title={art['title']}")
        print(f"   paragraphs(p)={h.count('<p>')} blanks={h.count('<p><br></p>')}")
    print("wrote", OUT, OUT.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
