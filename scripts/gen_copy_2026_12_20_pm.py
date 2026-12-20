#!/usr/bin/env python3
"""2026-12-20 오후 네이버 카페 원클릭 복붙 페이지(pv/copy-2026-12-20-pm.html) 생성.

한 페이지에 4편:
  1) 쇼다마 공개 게시판(menus/91)  — 4콩이 원고 §1부 3번 (2026-12-20 13:30 회차)
  2) 쇼다마 수강생 게시판(menus/90) — 4콩이 원고 §2부 3번 (2026-12-20 16:30 회차)
  3) 피클·뮤즈 카페 — 4콩이 원고 §2 (주말 초대장 나눔 안내)
  4) 피클·뮤즈 카페 — 4콩이 원고 §4 (피클 AI가 막힌 곳 총정리)

원본 md의 [소제목]/[강조]/[핵심] 표시를 문단별 서식으로 옮긴다.
  H -> <span style="font-size:24px;color:#0078cb;"><b>…</b></span>
  P -> <span style="font-size:19px;color:#0078cb;"><b>…</b></span>
  R -> <span style="font-size:19px;color:#e53935;"><b>…</b></span>
  B -> 일반 문단 <span style="font-size:19px;">…</span>
       (줄 안에 [강조]/[핵심] 마커가 있으면 그 뒤 문장도 19px + 색 + 굵게 인라인 서식)
  FH-> 쇼다마 필수 하단 템플릿 제목: 24px 굵게 빨강 #e53935
  FL-> 쇼다마 필수 하단 템플릿 링크 블록(보라 vo.la, 20px)
문단 사이(그리고 마지막 문단 뒤)에는 <p><br></p> 빈 줄 1줄.

글자 크기(2026-12-20 근이님 확정 — 40·50대 모바일 가독성): 본문·목록·인라인 강조/핵심 19px,
소제목 24px. 기존 소제목과 같은 인라인 span font-size 방식(네이버 카페 에디터 붙여넣기 호환).
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "pv" / "copy-2026-12-20-pm.html"

SHODAMA_MD = ROOT / "memory/clones/1894b4c8-4hokongi3/pickle/2026-12-16-1442/received/0-2026-12-16-shodama-ai-seller-6posts.md"
PICKLE_MD = ROOT / "memory/clones/1894b4c8-4hokongi3/pickle/2026-12-16-1447/received/0-2026-12-16-picklemuse-naver-cafe-1219-20-10posts.md"

TAG_RE = re.compile(r"^\[(소제목|강조|핵심): [^\]]+\]\s?")
INLINE_RE = re.compile(r"\[(강조|핵심): [^\]]+\]\s?")

BODY_PX = 19   # 일반 본문·목록·인라인 강조/핵심
HEAD_PX = 24   # 소제목(파랑) · 쇼다마 하단 템플릿 제목(빨강)

# 쇼다마 필수 하단 템플릿 (2026-12-19 확정 — 공개·수강생 게시판 구분 없이 모든 쇼다마 글 맨 아래)
FOOTER_BLOCKS = [
    {"t": "FH", "text": "2027년 NEW 쇼다마+AI 1기 모집 🔥"},
    {"t": "FL", "url": "https://vo.la/6uSLMq"},
    {"t": "FH", "text": "2027년 NEW 쇼다마+AI 카카오톡 상담 🔥"},
    {"t": "FL", "url": "https://vo.la/RM3KWQ"},
]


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


def inline_b_line(line: str) -> str:
    """일반 문단의 한 줄 — 줄 전체를 19px span으로 감싸고,
    [강조]/[핵심] 인라인 마커 뒤 문장은 19px + 색 + 굵게."""
    m = INLINE_RE.search(line)
    if not m:
        assert "[" + "강조:" not in line and "[" + "핵심:" not in line, f"남은 태그: {line[:80]}"
        return f'<span style="font-size:{BODY_PX}px;">{html.escape(line, quote=False)}</span>'
    before = line[:m.start()]
    after = line[m.end():]
    color = "#0078cb" if m.group(1) == "강조" else "#e53935"
    assert not INLINE_RE.search(after), f"인라인 마커가 한 줄에 2개: {line[:80]}"
    before_html = (f'<span style="font-size:{BODY_PX}px;">{html.escape(before, quote=False)}</span>'
                   if before else "")
    return (before_html
            + f'<span style="font-size:{BODY_PX}px;color:{color};"><b>{html.escape(after, quote=False)}</b></span>')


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
        return f'<span style="font-size:{HEAD_PX}px;color:#0078cb;"><b>{e}</b></span>'
    if style == "P":
        return f'<span style="font-size:{BODY_PX}px;color:#0078cb;"><b>{e}</b></span>'
    if style == "R":
        return f'<span style="font-size:{BODY_PX}px;color:#e53935;"><b>{e}</b></span>'
    return inline_b_line(line)


def block_html(b: dict) -> str:
    t = b["t"]
    if t == "FH":
        e = html.escape(b["text"], quote=False)
        return f'<p><span style="font-size:{HEAD_PX}px;color:#e53935;"><b>{e}</b></span></p>'
    if t == "FL":
        u = html.escape(b["url"], quote=True)
        return (f'<p><a href="{u}" target="_blank" rel="noopener" '
                f'style="display:inline-block;padding:14px 22px;border:2px solid #1d4ed8;'
                f'border-radius:14px;background:#eff6ff;text-decoration:none;">'
                f'<span style="font-size:20px;color:#1d4ed8;"><b>{html.escape(b["url"], quote=False)}</b></span></a></p>')
    if t in ("P", "R"):
        color = "#0078cb" if t == "P" else "#e53935"
        joined = "<br>".join(html.escape(line, quote=False) for line in b["lines"])
        inner = f'<span style="font-size:{BODY_PX}px;color:{color};"><b>{joined}</b></span>'
    elif t == "H":
        inner = inline_html("H", b["lines"][0], True)
    else:
        inner = "<br>".join(inline_html("B", line, False) for line in b["lines"])
    return f"<p>{inner}</p>"


def blocks_html(blocks: list[dict]) -> str:
    out: list[str] = []
    for b in blocks:
        out.append(block_html(b))
        out.append("<p><br></p>")
    return "\n".join(out)


def _strip_inline(line: str) -> str:
    return INLINE_RE.sub("", line)


def blocks_plain(blocks: list[dict]) -> str:
    parts: list[str] = []
    for b in blocks:
        if b["t"] == "FH":
            parts.append(b["text"])
        elif b["t"] == "FL":
            parts.append(b["url"])
        else:
            parts.append("\n".join(_strip_inline(line) for line in b["lines"]))
    return "\n\n".join(parts)


# ── SEO 편집 (2026-12-19 근이님 지시: 제목 앞부분·본문 첫 문단·소제목에 검색 핵심 키워드) ──

SHODAMA_PUBLIC_TITLE = (
    "[실전 후기] 신규 상품 1개 등록 — 키워드 조사·마진표·상세 초안까지 AI에게 맡겨 본 순서",
    "[실전 후기] 쇼다마 이맛쇼 셀러의 신규 상품 1개 등록 — 키워드·마진표·상세 초안 AI 자동화 순서",
)
SHODAMA_PUBLIC_EDITS = [
    ("사입 셀러든 위탁 셀러든, 1인 운영이면 이 한 건에 보통 반나절이 날아갑니다.",
     "사입 셀러든 위탁 셀러든, 온라인 셀러 1인 운영이면 이 한 건에 보통 반나절이 날아갑니다."),
    ("이번 글에서는 이 과정을 피클과 함께 '조사 → 계산 → 초안 → 검수'로 나눠 진행한 순서를 공유할게요.",
     "이번 글에서는 이 과정을 AI 비서 피클과 함께 '조사 → 계산 → 초안 → 검수'로 나눠 진행한 순서를 공유할게요."),
    ("이제 가장 시간이 많이 드는 상세 이야기 차례입니다.",
     "이제 가장 시간이 많이 드는 상세페이지 차례입니다."),
]

SHODAMA_STUDENT_TITLE = (
    "[수강생 노트 ③] 상세페이지·발주·정산 편 — 상세 카피 초안과 대조표를 뽑는 지시문 7개",
    "[수강생 노트 ③] 상세페이지·발주·정산 편 — 상세 카피 초안과 대조표를 뽑는 지시문 7개",
)
SHODAMA_STUDENT_EDITS = [
    ("상세페이지는 '쓰는 일'이고, 발주와 정산은 '맞춰 보는 일'이에요.",
     "쇼핑몰 상세페이지는 '쓰는 일'이고, 발주와 정산은 '맞춰 보는 일'이에요."),
    ("둘 다 양이 많고 실수가 잦은 반복 작업이라, 초안과 대조표를 AI에게 먼저 만들게 하면 속도가 확 달라집니다.",
     "둘 다 양이 많고 실수가 잦은 쇼핑몰 반복 작업이라, 초안과 대조표를 AI에게 먼저 만들게 하면 속도가 확 달라집니다."),
    ("[소제목: 크게/볼드] 먼저 지킬 원칙 3가지",
     "[소제목: 크게/볼드] 쇼핑몰 상세페이지·발주 자동화 전에 먼저 지킬 원칙 3가지"),
    ("[소제목: 크게/볼드] ① 상세페이지 7단 구성안 지시문",
     "[소제목: 크게/볼드] ① 쇼핑몰 상세페이지 7단 구성안 지시문"),
    ("[소제목: 크게/볼드] ② 후킹 문구 5안 지시문",
     "[소제목: 크게/볼드] ② 상세페이지 후킹 문구 5안 지시문"),
    ("[소제목: 크게/볼드] 자동화 팁 — 반복 업무로 굳히는 방법",
     "[소제목: 크게/볼드] 쇼핑몰 자동화 팁 — 반복 업무로 굳히는 방법"),
]

PICKLE_INVITE_TITLE = (
    "피클 초대장 · 뮤즈 AI 초대 코드 주말 나눔 안내 — 신청 양식과 꼭 지킬 5가지",
    "피클 초대장 · 뮤즈 AI 초대 코드 주말 나눔 안내 — 신청 양식과 꼭 지킬 5가지",
)
PICKLE_INVITE_EDITS: list[tuple[str, str]] = []

PICKLE_BLOCKED_TITLE = (
    "피클 AI가 막힌 곳 총정리 — 네이버·쿠팡·코레일·무신사·통신사 제한과 현실적인 대처법",
    "피클 AI가 막힌 곳 총정리 — 네이버·쿠팡·코레일·무신사·통신사 제한과 현실적인 대처법",
)
PICKLE_BLOCKED_EDITS: list[tuple[str, str]] = []


def main() -> int:
    sd1_title, sd1_body = md_section(SHODAMA_MD, "## 3. ", "## 4. ")
    sd2_title, sd2_body = md_section(SHODAMA_MD, "## 6. ", "## 운영진용 메모")
    pi_title, pi_body = md_section(PICKLE_MD, "## 2. ", "## 3. ")
    pb_title, pb_body = md_section(PICKLE_MD, "## 4. ", "## 5. ")

    def title_after(title: str, edit: tuple[str, str], label: str) -> str:
        assert title == edit[0], f"[{label}] 제목 원문 불일치: {title!r}"
        return edit[1]

    articles = [
        {
            "id": "shodama-public",
            "n": "1",
            "cafe": "쇼다마 카페",
            "cafeHost": "cafe.naver.com/emshow",
            "cafeUrl": "https://cafe.naver.com/emshow",
            "board": "AI 에이전트 활용 꿀팁🚀",
            "visibility": "전체 공개 · 13:30 회차",
            "title": title_after(sd1_title, SHODAMA_PUBLIC_TITLE, "shodama-public"),
            "tags": "쇼다마, 이맛쇼, 신규상품등록, 상품등록, 쇼핑몰자동화, 키워드조사, 마진계산, 상세페이지, AI비서, 피클, 온라인셀러, 스마트스토어",
            "img": "assets/2026-12-20-pm/shodama-public-newproduct-2026-12-20-pm.png",
            "imgName": "쇼다마-신규상품등록-AI자동화-2026-12-20.png",
            "imgAlt": "1번 글 대표 카드 이미지 — 신규 상품 1개 등록 AI 자동화: 키워드 조사 → 마진표 → 상세 초안까지 4단계",
            "blocks": build_blocks(sd1_body, SHODAMA_PUBLIC_EDITS, "shodama-public") + FOOTER_BLOCKS,
            "footer": True,
        },
        {
            "id": "shodama-student",
            "n": "2",
            "cafe": "쇼다마 카페",
            "cafeHost": "cafe.naver.com/emshow",
            "cafeUrl": "https://cafe.naver.com/emshow",
            "board": "AI 자동화 실전 노트🅰️",
            "visibility": "수강생 전용 · 멤버공개 · 16:30 회차",
            "title": title_after(sd2_title, SHODAMA_STUDENT_TITLE, "shodama-student"),
            "tags": "쇼다마, 이맛쇼, 상세페이지, 발주서, 정산대조, 쇼핑몰자동화, AI지시문, 쇼핑몰 운영, 스마트스토어, 위탁셀러, 사입셀러, AI비서",
            "img": "assets/2026-12-20-pm/shodama-student-detail-2026-12-20-pm.png",
            "imgName": "쇼다마-수강생노트-상세발주정산-2026-12-20.png",
            "imgAlt": "2번 글 대표 카드 이미지 — 상세페이지·발주·정산: 상세 카피 초안과 대조표를 뽑는 AI 지시문 7개",
            "blocks": build_blocks(sd2_body, SHODAMA_STUDENT_EDITS, "shodama-student") + FOOTER_BLOCKS,
            "footer": True,
        },
        {
            "id": "picklemuse-invite",
            "n": "3",
            "cafe": "피클 · 뮤즈 카페",
            "cafeHost": "cafe.naver.com/picklemuse",
            "cafeUrl": "https://cafe.naver.com/picklemuse",
            "board": "AI 비서 실전 꿀팁 & 프롬프트📚",
            "visibility": "",
            "title": title_after(pi_title, PICKLE_INVITE_TITLE, "picklemuse-invite"),
            "tags": "#피클초대장 #뮤즈AI #뮤즈AI초대코드 #피클뮤즈 #피클앱 #ai비서피클 #피클플러스 #AI비서 #피클AI",
            "img": "assets/2026-12-20-pm/picklemuse-invite-2026-12-20-pm.png",
            "imgName": "피클뮤즈-초대장나눔안내-2026-12-20.png",
            "imgAlt": "3번 글 대표 카드 이미지 — 피클 초대장 · 뮤즈 AI 초대 코드 주말 나눔 안내: 신청 양식과 꼭 지킬 5가지",
            "blocks": build_blocks(pi_body, PICKLE_INVITE_EDITS, "picklemuse-invite"),
            "footer": False,
        },
        {
            "id": "picklemuse-blocked",
            "n": "4",
            "cafe": "피클 · 뮤즈 카페",
            "cafeHost": "cafe.naver.com/picklemuse",
            "cafeUrl": "https://cafe.naver.com/picklemuse",
            "board": "AI 비서 실전 꿀팁 & 프롬프트📚",
            "visibility": "",
            "title": title_after(pb_title, PICKLE_BLOCKED_TITLE, "picklemuse-blocked"),
            "tags": "#피클AI #피클접근제한 #네이버 #쿠팡 #코레일 #피클AIPC #피클AI사용법 #AI비서 #피클에이전트 #피클앱",
            "img": "assets/2026-12-20-pm/picklemuse-blocked-2026-12-20-pm.png",
            "imgName": "피클뮤즈-접근제한총정리-2026-12-20.png",
            "imgAlt": "4번 글 대표 카드 이미지 — 피클 AI가 막힌 곳 총정리: 네이버·쿠팡·코레일·무신사·통신사 제한과 대처법",
            "blocks": build_blocks(pb_body, PICKLE_BLOCKED_EDITS, "picklemuse-blocked"),
            "footer": False,
        },
    ]

    for art in articles:
        art["html"] = blocks_html(art["blocks"])
        art["plain"] = blocks_plain(art["blocks"])
        h = art["html"]
        assert "[소제목" not in h and "[강조" not in h and "[핵심" not in h, f"{art['id']} 태그 잔존"
        assert "&lt;" not in art["plain"] and "&gt;" not in art["plain"]
        assert "[소제목" not in art["plain"] and "[강조" not in art["plain"] and "[핵심" not in art["plain"]
        # 모든 본문 문단(빈 줄 제외)에 글자 크기가 명시됐는지 검사 — 빠진 문단 0개
        ps = re.findall(r"<p>(.*?)</p>", h, re.S)
        blanks = [p for p in ps if p.strip() == "<br>"]
        nonempty = [p for p in ps if p.strip() and p.strip() != "<br>"]
        assert len(nonempty) == len(art["blocks"]), f"{art['id']} 문단 수 불일치"
        missing = [p for p in nonempty if "font-size:" not in p]
        assert not missing, f"{art['id']} 글자 크기 누락 문단: {missing[:1]}"
        assert all(("font-size:19px" in p) or ("font-size:24px" in p) or ("font-size:20px" in p)
                   for p in nonempty), f"{art['id']} 허용 밖 글자 크기"
        if not art["footer"]:
            assert "font-size:20px" not in h, f"{art['id']} 링크 블록 외 20px"

    footer_hint = (' · 맨 아래 <strong style="color:#e53935">모집 제목 24px 빨강(#e53935)</strong>'
                   ' + <strong style="color:#1d4ed8">보라 링크 블록 2개</strong>')
    cards = []
    for art in articles:
        vis = (f' · <span class="vis">{html.escape(art["visibility"])}</span>'
               if art["visibility"] else "")
        hint_extra = footer_hint if art["footer"] else ""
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
      <button class="btn btn-primary btn-big" type="button" data-copy="body" data-art="{art["id"]}">📋 본문 서식 그대로 복사</button>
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
    <p class="hint">본문 버튼을 누르면 <strong>본문 19px</strong> · <strong>소제목 24px 굵게 파랑(#0078cb)</strong> · <strong style="color:#0078cb">강조 파랑 굵게</strong> · <strong style="color:#e53935">주의 빨강(#e53935) 굵게</strong> · 문단 사이 빈 줄 1줄{hint_extra}이 그대로 담겨요. 카페 본문 칸에 <kbd>Ctrl</kbd>+<kbd>V</kbd> 하세요.</p>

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
        "date": "2026-12-20",
        "slot": "pm",
        "articles": [{k: a[k] for k in ("id", "n", "cafe", "cafeHost", "cafeUrl", "board",
                                         "visibility", "title", "tags", "img", "imgName",
                                         "imgAlt", "html", "plain")} for a in articles],
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    template = (REPO / "scripts" / "copy_2026_12_20_pm_template.html").read_text(encoding="utf-8")
    page = template.replace("<!--CARDS-->", "".join(cards)).replace("/*__DATA__*/", data_json)
    OUT.write_text(page, encoding="utf-8")

    for art in articles:
        h = art["html"]
        print(f"[{art['id']}] blocks={len(art['blocks'])} "
              f"H24={h.count('font-size:24px;color:#0078cb;')} "
              f"BODY19_spans={h.count('font-size:19px;')} "
              f"강조파랑={h.count('font-size:19px;color:#0078cb;')} "
              f"핵심빨강={h.count('font-size:19px;color:#e53935;')} "
              f"FH24={h.count('font-size:24px;color:#e53935;')} FL={h.count('color:#1d4ed8;')}")
        print(f"   title={art['title']}")
        print(f"   paragraphs(p)={h.count('<p>')} blanks={h.count('<p><br></p>')}")
    print("wrote", OUT, OUT.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
