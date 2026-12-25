#!/usr/bin/env python3
"""2026-12-25 AI 에이전트 수익화 연구소(aiagentprofit) 원클릭 복붙 페이지 생성.

원본 원고 2편(memory/history/2026-12-25.md 10:37 / 13:35 대화 원문 그대로):
  1) 피클 · 뮤즈 · 톡톡박사 · 모두의AI, 2027년 기준 한눈에 비교 정리
  2) [12/25] 피클(Pickle) AI 비서 초대장 링크 바로 나눔합니다

서식 규칙(근이님 요청):
  H(소제목 ■ ...) -> 24px · 굵게 · 파랑 #1d4ed8
  B(본문)         -> 19px · 진한 회색 #1f2937
  인라인 [[B:…]]  -> 19px · 파랑 #1d4ed8 · 굵게
  인라인 [[R:…]]  -> 19px · 빨강 #dc2626 · 굵게
  R(한 줄 전체)   -> 19px · 빨강 #dc2626 · 굵게
  P(한 줄 전체)   -> 19px · 파랑 #1d4ed8 · 굵게
  G(구분선)       -> 19px · 회색 #9ca3af
모든 문단·소제목·항목 사이에 실제 빈 줄 1줄(<p><br></p>)을 둔다.
"""
import html
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "pv" / "2026-12-25-aiagentprofit.html"
TEMPLATE = REPO / "scripts" / "copy_2026_12_25_aiagentprofit_template.html"
ASSET_DIR = "assets/2026-12-25-aiagentprofit"

BODY_PX = 19
HEAD_PX = 24
BLUE = "#1d4ed8"
RED = "#dc2626"
BODY = "#1f2937"
GREY = "#9ca3af"

INLINE = re.compile(r"\[\[(B|R):(.*?)\]\]", re.S)
DIVIDER = "────────────"

FORBIDDEN = ["콩이", "근이", "비서실", "운영진", "내부용", "내부 규칙", "4콩이"]


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def body_span(text: str) -> str:
    """본문 한 줄: 일반 구간은 19px #1f2937, [[B:..]]/[[R:..]]는 파랑/빨강 굵게."""
    out = []
    pos = 0
    for m in INLINE.finditer(text):
        if m.start() > pos:
            seg = text[pos:m.start()]
            if seg:
                out.append(f'<span style="font-size:{BODY_PX}px;color:{BODY};">{esc(seg)}</span>')
        color = BLUE if m.group(1) == "B" else RED
        out.append(f'<span style="font-size:{BODY_PX}px;color:{color};"><b>{esc(m.group(2))}</b></span>')
        pos = m.end()
    if pos < len(text):
        seg = text[pos:]
        out.append(f'<span style="font-size:{BODY_PX}px;color:{BODY};">{esc(seg)}</span>')
    return "".join(out)


def block_html(b: dict) -> str:
    t = b["t"]
    text = b["text"]
    lead = ""
    if text.startswith("  "):
        n = len(text) - len(text.lstrip(" "))
        lead = "&nbsp;" * n
        text = text.lstrip(" ")
    if t == "H":
        inner = f'<span style="font-size:{HEAD_PX}px;color:{BLUE};"><b>{esc(text)}</b></span>'
    elif t == "R":
        inner = f'<span style="font-size:{BODY_PX}px;color:{RED};"><b>{esc(text)}</b></span>'
    elif t == "P":
        inner = f'<span style="font-size:{BODY_PX}px;color:{BLUE};"><b>{esc(text)}</b></span>'
    elif t == "G":
        inner = f'<span style="font-size:{BODY_PX}px;color:{GREY};">{esc(text)}</span>'
    else:
        inner = body_span(text)
    return f"<p>{lead}{inner}</p>"


def block_plain(b: dict) -> str:
    return INLINE.sub(lambda m: m.group(2), b["text"])


def blocks_html(blocks: list[dict]) -> str:
    out: list[str] = []
    for b in blocks:
        out.append(block_html(b))
        out.append("<p><br></p>")
    return "\n".join(out)


def blocks_plain(blocks: list[dict]) -> str:
    return "\n\n".join(block_plain(b) for b in blocks)


def B(text: str) -> dict:
    return {"t": "B", "text": text}


def H(text: str) -> dict:
    return {"t": "H", "text": text}


def R(text: str) -> dict:
    return {"t": "R", "text": text}


def P(text: str) -> dict:
    return {"t": "P", "text": text}


def G() -> dict:
    return {"t": "G", "text": DIVIDER}


# ───────────────────────── 1번 글 — 4대 AI 비교 ─────────────────────────
ARTICLE_1_BLOCKS = [
    B("2026년 12월 지금, 한국에서 가장 많이 찾는 AI 비서는"),
    B("[[B:피클 AI(Pickle)]] · [[B:뮤즈 AI(Meta Muse)]] · [[B:톡톡박사]] · [[B:모두의AI]] 4가지예요."),
    B("이름만 들어도 헷갈리는 네 가지를"),
    B("[[B:'자동화 · 수익화 · 실생활 기준']]으로 깔끔하게 비교해 봤습니다!"),
    R("(기능·요금·혜택은 서비스 정책에 따라 바뀔 수 있어요.)"),
    G(),
    H("■ 1. 피클 AI (Pickle) — 말로 시키면 직접 끝내 오는 AI 비서"),
    B("· [[B:한 줄 소개:]] 답만 하는 챗봇이 아니라, 부탁한 일을 [[R:직접 처리해 결과를 가져다주는]] 개인 AI 비서예요."),
    B("· [[B:강점:]] [[B:메일·캘린더 자동 브리핑]], [[B:반복 일정 자동화]], [[B:브라우저 조회·예약·신청서 작성]], [[B:전화 확인]]까지 한 번에 맡길 수 있어요."),
    B("· [[B:최근 포인트:]] 직접 만든 도구를 올리고 공유할 수 있는 [[B:미니앱 스토어]] 생태계까지 열려서, 1인 사업자·부업 하시는 분들의 활용 폭이 훨씬 넓어졌어요."),
    B("· [[B:무료 범위:]] [[B:기본 무료]] + 하루 사용량 한도(매일 새벽 4시 초기화). 초대장으로 가입하면 초대한 사람·가입한 사람 모두 [[R:전체 초기화 티켓]]을 받아요."),
    B("· [[B:추천 대상:]] 메일·정리·조회·반복 업무를 통째로 맡기고 싶은 직장인·자영업자·1인 사업자"),
    G(),
    H("■ 2. 뮤즈 AI (Meta Muse) — 이미지·10초 영상까지 만드는 메타의 AI 비서"),
    B("· [[B:한 줄 소개:]] 2026년 12월 10일 한국에 출시된 메타의 개인 AI 비서로, 만 18세 이상이면 메타 계정으로 앱·PC 웹에서 [[B:무료 시작]]해요."),
    B("· [[B:강점:]] 채팅으로 [[B:문서·표·이미지]]를 만들고, 소리가 들어간 [[R:10초 안팎 세로 영상]]까지 제작해요. 11번가·무신사·요기요·올리브영 등 [[B:국내 서비스 연동]]도 돼요."),
    B("· [[B:무료 범위:]] [[B:기본 무료]] + 사용량 한도(더 쓰면 유료 구독). 초대 코드는 필수가 아니지만, 가입 후 [[R:48시간 내 입력하면 양쪽 보너스]]가 있어요."),
    B("· [[B:추천 대상:]] 인스타·스레드용 이미지·숏폼을 한 곳에서 만들고 싶은 분"),
    G(),
    H("■ 3. 톡톡박사 — 카카오톡에서 바로 쓰는 생활·공공 AI 비서"),
    B("· [[B:한 줄 소개:]] 별도 앱 설치 없이 카카오톡에서 바로 만나는 카카오 컨소시엄의 '모두의AI' 서비스예요."),
    B("· [[B:강점:]] [[B:정부 혜택·미세먼지·청약 정보 '선톡' 알림]], [[B:전자증명서 발급]], [[B:국민연금 조회]], [[B:KTX 조회·예매]], [[B:HWP 편집]]까지 대화로 이어져요."),
    B("· [[B:무료 범위:]] 기본 대화와 공공 서비스 [[B:무료]](일부 민간 특화 서비스는 추후 유료화 가능)."),
    B("· [[B:추천 대상:]] 새 앱 깔기 싫고, 카톡 안에서 혜택·증명서·KTX까지 끝내고 싶은 분"),
    G(),
    H("■ 4. 모두의AI — 정부 지원 국민 AI 3종 묶음"),
    B("· [[B:한 줄 소개:]] 과기정통부 지원으로 SK텔레콤·카카오·KT 세 팀이 만든 대국민 AI 서비스예요."),
    B("· [[B:세 가지 갈래:]]"),
    B("  - SKT '에이닷올': 전화 대신 걸기(SKT 가입자 우선) · 공공 증명서 79종 · KTX 예매"),
    B("  - 카카오 '톡톡박사': 카카오톡 · PC 웹 이용"),
    B("  - KT '이음큐브': 앱·웹·전화·지니TV·다음 포털 · 큰 글씨 '간편모드'"),
    B("· [[B:무료 범위:]] 기본 대화와 공공 서비스 [[R:무제한 무료]](최소 2030년까지 지원 기조)."),
    B("· [[B:추천 대상:]] 전화·TV처럼 익숙한 방식으로 쓰고 싶은 분, 부모님께 추천할 AI를 찾는 분"),
    G(),
    H("■ 한눈에 비교"),
    B("· [[B:피클 AI]] — [[B:직접 실행·자동화·미니앱]] / [[R:무료]]+하루 한도 / 1인 사업자·업무 자동화 추천"),
    B("· [[B:뮤즈 AI]] — [[B:이미지·10초 영상·커머스 연동]] / [[R:무료]]+한도 / SNS 콘텐츠 제작 추천"),
    B("· [[B:톡톡박사]] — [[B:카톡 속 생활·공공 혜택]] / [[R:무료]] / 별도 앱 없이 간편 사용 추천"),
    B("· [[B:모두의AI]] — [[B:전화·문자·TV 간편모드]] / [[R:기본·공공 무료]] / 부모님·공공서비스 추천"),
    G(),
    H("■ 마무리"),
    B("'무조건 하나만 정답'은 없어요."),
    B("[[B:직접 일 처리·자동화는 피클 AI]], [[B:이미지·짧은 영상은 뮤즈 AI]],"),
    B("[[B:카톡 속 공공 혜택은 톡톡박사]], [[B:전화·TV 간편 사용은 모두의AI]]가 잘 맞아요."),
    B("피클 AI 바로 시작하실 분은 아래 초대 링크로 들어가 보세요!"),
    R("[여기에 새 피클 초대 링크 단독 줄로 붙여넣기]"),
    B("궁금한 점이나 먼저 써 본 후기는 댓글로 편하게 남겨 주세요!"),
]

# ───────────────────── 2번 글 — [12/25] 피클 초대장 바로 나눔 ─────────────────────
ARTICLE_2_BLOCKS = [
    B("피클(Pickle) AI 비서 초대장, 오늘 바로 쓰실 수 있게 열어 둡니다!"),
    B("댓글 신청 기다리지 않으셔도 아래 링크로 바로 가입하실 수 있어요."),
    G(),
    H("■ 바로 가입하는 피클 초대 링크"),
    R("[여기에 새 피클 초대 링크 단독 줄로 붙여넣기]"),
    B("· 위 링크를 누르면 [[B:피클 가입 화면]]으로 바로 넘어갑니다."),
    B("· [[R:선착순]] 인원만큼만 열리니 먼저 쓰신 분이 우선이에요!"),
    B("· 초대장으로 가입하시면 초대한 사람·가입한 사람 모두 [[R:전체 초기화 티켓]]을 받아요."),
    G(),
    H("■ 가입하신 뒤에는 한 줄만 남겨 주세요"),
    B("가입 후 이 글 댓글에 [[B:'가입인사']]나 [[B:'피클한테 첫 번째로 시켜 본 일']] 한 줄 남겨 주세요."),
    B("처음 오신 분들이 무엇부터 써 볼지 찾는 데 큰 도움이 돼요!"),
    P("예) 오늘 밀린 메일 정리를 피클한테 맡겨 봤어요"),
    G(),
    H("■ 링크가 안 열리거나 소진됐다면?"),
    B("링크가 닫혔거나 [[R:'초대장이 소진되었습니다']] 안내가 보이면 댓글로 알려 주세요."),
    B("새 초대장이 열리는 대로 이 글 답글로 바로 이어 올릴게요!"),
    R("※ 무료 나눔만 합니다. 금전 거래·판매·재판매는 받지 않으며 확인 시 삭제됩니다."),
    G(),
    B("[[B:AI 에이전트 수익화 연구소]]에서는"),
    B("실전 자동화 · 미니앱 · 부수입 활용법을 계속 정리해 올리고 있어요."),
    B("궁금한 점은 댓글로 편하게 물어보세요!"),
]

SPECS = [
    {
        "id": "aiagentprofit-compare-1225",
        "n": "1",
        "board": "AI 에이전트 뉴스·비교",
        "visibility": "12/25(금) 발행용",
        "title": "피클 · 뮤즈 · 톡톡박사 · 모두의AI, 2027년 기준 한눈에 비교 정리",
        "tags": "#피클AI #뮤즈AI #톡톡박사 #모두의AI #AI비서 #AI에이전트 #AI수익화 #AI자동화 #피클초대장 #2027AI비교",
        "img": f"{ASSET_DIR}/card-1.png",
        "imgName": "AI수익화연구소-4대AI비교-대표-2026-12-25.png",
        "imgAlt": "대표 카드 이미지 — 피클·뮤즈·톡톡박사·모두의AI, 2027년 기준 4대 AI 비교",
        "blocks": ARTICLE_1_BLOCKS,
    },
    {
        "id": "aiagentprofit-invite-1225",
        "n": "2",
        "board": "🎁 초대장·이벤트 나눔",
        "visibility": "12/25(금) 발행용",
        "title": "[12/25] 피클(Pickle) AI 비서 초대장 링크 바로 나눔합니다",
        "tags": "#피클초대장 #피클초대링크 #피클AI #AI비서 #AI에이전트 #AI수익화 #무료나눔 #초대장나눔 #피클가입 #AI자동화",
        "img": f"{ASSET_DIR}/card-2.png",
        "imgName": "AI수익화연구소-피클초대장나눔-대표-2026-12-25.png",
        "imgAlt": "대표 카드 이미지 — [12/25] 피클(Pickle) AI 비서 초대장 링크 바로 나눔",
        "blocks": ARTICLE_2_BLOCKS,
    },
]

HOWTO_HINT = (
    "본문 버튼을 누르면 <strong>본문 19px 진한 회색(#1f2937)</strong> · "
    "<strong>소제목 24px 굵게 파랑(#1d4ed8)</strong> · "
    f'<strong style="color:{BLUE}">핵심 파랑 굵게</strong> · '
    f'<strong style="color:{RED}">핵심 빨강(#dc2626) 굵게</strong> · '
    "문단 사이 빈 줄 1줄까지 그대로 복사돼요. "
    "안 되는 브라우저에서는 자동으로 선택 복사 방식으로 넘어가요."
)


def card_html(art: dict) -> str:
    return f'''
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
      <button class="btn btn-primary btn-big" type="button" data-copy="body" data-art="{art["id"]}">📋 서식 포함 본문 복사</button>
    </div>

    <div class="cover-row">
      <a class="cover-thumb" href="{art["img"]}" target="_blank" rel="noopener" title="대표 카드 이미지 원본 보기">
        <img src="{art["img"]}" alt="{html.escape(art["imgAlt"])}" width="1200" height="800" loading="lazy" decoding="async" />
      </a>
      <div class="cover-info">
        <p class="cover-label">🖼️ 대표 카드 이미지 · 1200×800 PNG</p>
        <p class="cover-name">card-{art["n"]}.png</p>
        <a class="btn btn-img btn-big" href="{art["img"]}" download="{html.escape(art["imgName"])}" data-save-img="{art["id"]}">⬇️ 이미지 저장</a>
        <p class="cover-note">버튼을 누르면 새 탭 없이 바로 PNG 파일로 저장돼요(안 되면 버튼을 길게 눌러 저장). 카페 글쓰기에서 사진 첨부로 올려 주세요.</p>
      </div>
    </div>

    <p class="hint">{HOWTO_HINT}</p>

    <div class="tags-row">
      <span class="tags-label">🔎 참고 키워드</span>
      <span class="tags-text">{html.escape(art["tags"])}</span>
    </div>

    <details class="preview">
      <summary>👁 본문 미리보기 (서식 그대로 보기)</summary>
      <div class="pv-body">{art["html"]}</div>
    </details>

    <div class="rich-src" id="richsrc-{art["id"]}" aria-hidden="true">{art["html"]}</div>
  </section>'''


def main() -> int:
    articles = []
    for sp in SPECS:
        blocks = sp["blocks"]
        art = {
            "id": sp["id"], "n": sp["n"],
            "cafe": "AI 에이전트 수익화 연구소",
            "cafeHost": "cafe.naver.com/aiagentprofit",
            "cafeUrl": "https://cafe.naver.com/aiagentprofit",
            "board": sp["board"], "visibility": sp["visibility"],
            "title": sp["title"], "tags": sp["tags"],
            "img": sp["img"], "imgName": sp["imgName"], "imgAlt": sp["imgAlt"],
            "blocks": blocks,
        }
        art["html"] = blocks_html(blocks)
        art["plain"] = blocks_plain(blocks)
        articles.append(art)

    # ── 검증 ──
    for art in articles:
        h, plain = art["html"], art["plain"]
        aid = art["id"]
        for bad in FORBIDDEN:
            assert bad not in art["title"] and bad not in plain and bad not in h, f"{aid} 금지어 {bad}"
            assert bad not in html.escape(art["tags"]), f"{aid} 태그 금지어 {bad}"
        assert "&lt;" not in plain and "&gt;" not in plain
        ps = re.findall(r"<p>(.*?)</p>", h, re.S)
        blanks = [p for p in ps if p.strip() == "<br>"]
        nonempty = [p for p in ps if p.strip() and p.strip() != "<br>"]
        assert len(nonempty) == len(art["blocks"]), f"{aid} 문단 수 불일치"
        assert len(blanks) == len(nonempty), f"{aid} 빈 줄 수 불일치"
        seq = ["B" if (p.strip() == "<br>") else "T" for p in ps]
        assert all(not (seq[i] == "T" and seq[i + 1] == "T") for i in range(len(seq) - 1)), f"{aid} 빈 줄 누락"
        for p in nonempty:
            s = p.replace("&nbsp;", "").lstrip()
            has19 = ("font-size:19px" in s)
            has24 = ("font-size:24px" in s)
            assert has19 or has24, f"{aid} 허용 밖 글자 크기: {p[:80]}"
            if has24:
                assert "color:#1d4ed8" in s and "<b>" in s, f"{aid} 소제목 서식 오류: {p[:80]}"
                assert "font-size:24px" in s.split(">")[0], f"{aid} 소제목 크기 오류"
        # 모든 소제목(H) 다음에는 빈 줄이 온다
        for i, p in enumerate(ps):
            if "font-size:24px" in p:
                assert ps[i + 1].strip() == "<br>", f"{aid} 소제목 아래 빈 줄 누락"
        assert plain.count("\n\n") == len(art["blocks"]) - 1, f"{aid} plain 빈 줄"
        assert "[[B:" not in h and "[[R:" not in h and "[[B:" not in plain and "[[R:" not in plain
        assert art["title"].strip() == art["title"] and "\n" not in art["title"]

    # 제목 · 핵심 자구 확인
    t1, t2 = articles[0], articles[1]
    assert t1["title"] == "피클 · 뮤즈 · 톡톡박사 · 모두의AI, 2027년 기준 한눈에 비교 정리"
    assert t2["title"] == "[12/25] 피클(Pickle) AI 비서 초대장 링크 바로 나눔합니다"
    for key in ("초대 링크 단독 줄로 붙여넣기", "전체 초기화 티켓", "선착순", "무료 나눔만"):
        assert key in t2["plain"], f"2번 글 핵심 문구 누락: {key}"
    for key in ("초대 링크 단독 줄로 붙여넣기", "전체 초기화 티켓", "무료"):
        assert key in t1["plain"], f"1번 글 핵심 문구 누락: {key}"
    assert t2["html"].count(f'font-size:19px;color:{RED};"><b>') >= 4, "2번 글 빨강 강조 부족"
    assert "color:#1d4ed8" in t1["html"] and "color:#dc2626" in t1["html"]

    payload = {
        "date": "2026-12-25",
        "slot": "aiagentprofit",
        "articles": [{k: a[k] for k in ("id", "n", "cafe", "cafeHost", "cafeUrl", "board",
                                         "visibility", "title", "tags",
                                         "img", "imgName", "imgAlt", "html", "plain")}
                     for a in articles],
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    template = TEMPLATE.read_text(encoding="utf-8")
    page = template.replace("<!--CARDS-->", "".join(card_html(a) for a in articles)).replace("/*__DATA__*/", data_json)
    # 페이지 전체에도 금지어 0건
    for bad in FORBIDDEN:
        assert bad not in page, f"페이지 금지어 {bad}"
    OUT.write_text(page, encoding="utf-8")

    for art in articles:
        h = art["html"]
        print(f"[{art['id']}] blocks={len(art['blocks'])} "
              f"H24={h.count('font-size:24px;color:#1d4ed8;')} "
              f"BODY19={h.count('font-size:19px;color:#1f2937;')} "
              f"파랑강조={h.count('color:#1d4ed8;\"><b>')} "
              f"빨강강조={h.count('color:#dc2626;\"><b>')} "
              f"회색구분선={h.count('color:#9ca3af;')}")
        print(f"   title={art['title']} ({len(art['title'])}자)")
        print(f"   p={h.count('<p>')} blanks={h.count('<p><br></p>')} plain_chars={len(art['plain'])}")
    print("wrote", OUT, OUT.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
