#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 쇼다마 기초 자료 1탄 — 원클릭 복붙 페이지 빌더
copy-2026-12-21-starter-kit.html
"""
import json
import os
import re
from urllib.parse import quote

PV = "/workspace/work/kong-office-pv1219/pv"
TPL = os.path.join(PV, "copy-2026-12-21-shodama-public.html")
OUT = os.path.join(PV, "copy-2026-12-21-starter-kit.html")

ART_ID = "shodama-starter-1221"
TITLE = "[기초 자료 1탄] 초보 셀러 AI 비서 첫 세팅 & 매일 체크리스트 — 가입부터 아침 5분 루틴까지 1장 요약 (무료 PDF)"
TAGS = "쇼다마, 이맛쇼, AI비서, 초보셀러, 온라인셀러, 쇼핑몰자동화, 스마트스토어, AI지시문, 체크리스트, 무료자료, 아침루틴, 셀러, 부업"

PDF_NAME = "초보-셀러-AI-비서-첫-세팅-체크리스트.pdf"
PDF_REL = "assets/2026-12-21-starter-kit/" + PDF_NAME
PDF_HREF = "assets/2026-12-21-starter-kit/" + quote(PDF_NAME)
PDF_DIRECT = "https://richcopy.github.io/kong-office/pv/assets/2026-12-21-starter-kit/" + PDF_NAME

BODY = 'font-size:19px;'
BLUE = 'font-size:19px;color:#0078cb;'
RED = 'font-size:19px;color:#e53935;'
HEAD = 'font-size:24px;color:#0078cb;'
FOOT_HEAD = 'font-size:24px;color:#d90429;'
LINK_STYLE = ('target="_blank" rel="noopener" style="display:inline-block;padding:14px 22px;'
              'border:2px solid #1d4ed8;border-radius:14px;background:#eff6ff;text-decoration:none;"')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def p_normal(inner):
    return '<p><span style="' + BODY + '">' + inner + '</span></p>'


def p_lines(lines, style=BODY):
    return '<p>' + '<br>'.join('<span style="' + style + '">' + esc(l) + '</span>' for l in lines) + '</p>'


def p_head(text):
    return '<p><span style="' + HEAD + '"><b>' + esc(text) + '</b></span></p>'


def p_foot_head(text):
    return '<p><span style="' + FOOT_HEAD + '"><b>' + esc(text) + '</b></span></p>'


def p_blue(text):
    return '<p><span style="' + BLUE + '"><b>' + esc(text) + '</b></span></p>'


def p_caution(text):
    return '<p><span style="' + RED + '"><b>' + esc(text) + '</b></span></p>'


BLANK = '<p><br></p>'
blocks = []


def add(html):
    blocks.append(html)


# ── 본문 ────────────────────────────────────────────────────────────────────
add(p_normal("쇼핑몰을 처음 시작하면 뭘 먼저 해야 할지부터 막막하죠."))

add(p_lines([
    "특히 40·50대 초보 셀러라면 AI라는 말 자체가",
    "부담스럽게 느껴질 수 있어요.",
]))

add(p_lines([
    "그래서 오늘은 가입부터 하루 5분 아침 루틴까지,",
    "딱 한 장으로 정리한 기초 자료 1탄을 준비했습니다.",
]))

add(p_head("📄 기초 자료 1탄 — 초보 셀러 AI 비서 첫 세팅 & 매일 체크리스트"))

add(p_lines([
    "이 글 맨 아래 [첨부파일]에 올려 둔 PDF 한 장이에요.",
    "인쇄해서 책상 앞에 붙여 놓고 그대로 따라 하시면 됩니다.",
]))

add(p_head("1단계 — AI 비서 첫 세팅, 세 가지만 하면 끝"))

add(p_lines([
    "① 가입하기 — 무료 AI 비서 앱(예: ChatGPT·제미나이·클로드 중 하나)을 열고",
    "구글·이메일 계정으로 1분 만에 가입합니다.",
]))

add(p_lines([
    "② 첫 대화 — 채팅창에 내 상황을 한 번에 알려 주세요.",
]))

add(p_blue("\"나는 [○○]을 파는 초보 셀러야. 답은 짧고 쉽게, 한 번에 하나씩 해 줘.\""))

add(p_lines([
    "③ 내 규칙 저장 — 매일 쓰는 지시문을 메모에 저장해 두고,",
    "[ ] 안 숫자만 내 상품으로 바꿔 다시 씁니다.",
]))

add(p_head("2단계 — 매일 아침 5분 루틴, AI 지시문 5줄"))

add(p_lines([
    "아래 5줄을 그대로 복사해서 매일 아침 하나씩만 써 보세요.",
    "[ ] 안만 내 상황으로 바꾸시면 됩니다.",
]))

add(p_blue("① 아침 일정 정리 — \"오늘 날짜와 요일을 알려 줘. 오늘 내가 챙길 일 3가지를 우선순위로 정리해 줘. 내 상황: [오늘 할 일 붙여넣기]\""))

add(p_blue("② 재고 점검 — \"아래 재고 목록에서 5개 이하로 남은 상품만 뽑아 품절 위험 순으로 표로 정리해 줘. [재고 목록 붙여넣기]\""))

add(p_blue("③ 고객 문의 답장 — \"고객 문의에 답할 정중한 답장 초안을 짧게·자세히 2개 써 줘. 문의: [문의 내용 붙여넣기]\""))

add(p_blue("④ 오늘 콘텐츠 1개 — \"내 상품 [상품명]으로 블로그·SNS에 올릴 짧은 글 1개, 제목 후보 3개, 해시태그 5개를 써 줘.\""))

add(p_blue("⑤ 하루 마감 정리 — \"오늘 한 일을 3줄로 정리하고, 내일 아침에 먼저 할 일 1가지를 알려 줘.\""))

add(p_head("3단계 — 꼭 지킬 주의사항 3가지"))

add(p_caution("① 고객 이름·전화번호·주소·계좌 같은 개인정보는 AI에 넣지 마세요. 대화 내용은 저장될 수 있습니다."))

add(p_caution("② 가격·마진·인증·법률 같은 숫자와 규정은 AI 답을 초안으로만 쓰고, 반드시 내가 한 번 더 확인하세요."))

add(p_caution("③ AI가 쓴 문구를 그대로 올리지 말고, 내 상품·내 경험을 한 줄 넣어 내 말투로 다듬으세요."))

add(p_head("2027 NEW 쇼다마+AI 1기에서는"))

add(p_lines([
    "이 자료는 AI에게 무엇을, 어떻게 부탁하면 되는지",
    "첫걸음만 담았어요.",
]))

add(p_lines([
    "2027년 1월에 시작하는 NEW 쇼다마+AI 1기에서는",
    "상품 등록·마진 계산·상세페이지·콘텐츠 제작까지",
    "AI에게 어디까지 맡기고 어디는 내가 결정할지 함께 잡아 갑니다.",
]))

add(p_lines([
    "무료 PDF 받아서 오늘 아침 5분부터 시작해 보세요.",
    "다음 2탄에서는 마진·수수료 계산기도 준비할게요.",
]))

add(p_head("💬 댓글로 알려 주세요"))

add(p_lines([
    "오늘 5개 지시문 중 가장 먼저 써 보고 싶은 건 몇 번인가요?",
    "· ① 아침 일정 정리",
    "· ② 재고 점검",
    "· ③ 고객 문의 답장",
    "· ④ 콘텐츠 초안",
    "· ⑤ 하루 마감 정리",
]))

add(p_normal("번호 하나만 남겨 주셔도 좋아요. 많이 궁금한 것부터 다음 자료에서 더 자세히 풀어 드릴게요."))

# ── 하단 필수 템플릿 2세트 ──────────────────────────────────────────────────
add(p_foot_head("2027년 NEW 쇼다마+AI 1기 모집 🔥"))
blocks.append('<p><a href="https://vo.la/6uSLMq" ' + LINK_STYLE + '><span style="font-size:20px;color:#1d4ed8;"><b>https://vo.la/6uSLMq</b></span></a></p>')
add(p_foot_head("2027년 NEW 쇼다마+AI 카카오톡 상담 🔥"))
blocks.append('<p><a href="https://vo.la/RM3KWQ" ' + LINK_STYLE + '><span style="font-size:20px;color:#1d4ed8;"><b>https://vo.la/RM3KWQ</b></span></a></p>')

html_body = ('\n' + BLANK + '\n').join(blocks) + '\n' + BLANK


def to_plain(bs):
    out = []
    for b in bs:
        t = re.sub(r'<br\s*/?>', '\n', b)
        t = re.sub(r'<[^>]+>', '', t)
        t = t.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
        out.append(t)
    return '\n\n'.join(out)


plain_body = to_plain(blocks)

# ── 외부 채널 홍보 문구 세트 ─────────────────────────────────────────────────
WP_TITLE = "[무료 자료] 초보 셀러 AI 비서 첫 세팅 & 매일 체크리스트 1장 요약 (PDF)"
WP_HTML = (
    '<h2>초보 셀러 AI 비서 첫 세팅 &amp; 매일 체크리스트 (무료 PDF)</h2>\n'
    '<p>쇼핑몰을 처음 시작하면 뭘 먼저 해야 할지부터 막막합니다. 40·50대 초보 셀러라면 AI라는 말 자체가 부담스럽게 느껴질 수 있습니다.</p>\n'
    '<p>그래서 <b>가입·첫 대화 3단계 → 매일 아침 5분 AI 지시문 5줄 → 꼭 지킬 주의사항 3가지</b>를 A4 한 장으로 정리한 기초 자료 1탄을 무료로 준비했습니다.</p>\n'
    '<p style="font-size:19px;"><a href="' + PDF_DIRECT + '" target="_blank" rel="noopener"><b>📄 초보 셀러 AI 비서 첫 세팅 &amp; 매일 체크리스트 PDF 무료 다운로드</b></a></p>\n'
    '<p>인쇄해서 책상 앞에 붙여 놓고, 매일 아침 지시문 하나씩만 따라 해 보세요.</p>\n'
    '<p>2027년 1월에 시작하는 <b>NEW 쇼다마+AI 1기</b>에서는 상품 등록·마진 계산·상세페이지·콘텐츠 제작까지 AI에게 어디까지 맡기고 어디는 내가 결정할지 함께 잡아 갑니다.</p>\n'
    '<ul>\n'
    '  <li><a href="https://vo.la/6uSLMq" target="_blank" rel="noopener">2027년 NEW 쇼다마+AI 1기 모집</a></li>\n'
    '  <li><a href="https://vo.la/RM3KWQ" target="_blank" rel="noopener">2027년 NEW 쇼다마+AI 카카오톡 상담</a></li>\n'
    '</ul>'
)
WP_PLAIN = re.sub(r'<[^>]+>', '', WP_HTML.replace('</p>', '\n\n').replace('</li>', '\n').replace('</h2>', '\n\n')).replace('&amp;', '&').strip()

THREADS_TEXT = (
    "쇼핑몰 초보 셀러라면 AI 비서, 뭘 먼저 해야 할까요?\n\n"
    "가입·첫 대화 3단계 → 매일 아침 5분 AI 지시문 5줄 → 꼭 지킬 주의사항 3가지까지\n"
    "A4 한 장으로 정리한 무료 PDF 1탄 받아 가세요 📄\n\n"
    + PDF_DIRECT
)

INSTA_TEXT = (
    "초보 셀러 AI 비서 첫 세팅 1장 요약 📄\n\n"
    "✔ 가입·첫 대화 3단계\n"
    "✔ 매일 아침 5분 AI 지시문 5줄\n"
    "✔ 꼭 지킬 주의사항 3가지\n\n"
    "저장해 두고 아침마다 하나씩만 따라 해 보세요.\n"
    "무료 PDF는 프로필 링크에서 받을 수 있어요!\n\n"
    "#쇼다마 #AI비서 #초보셀러 #온라인셀러 #스마트스토어 #쇼핑몰자동화 #부업"
)

X_TEXT = (
    "초보 셀러 AI 비서 첫 세팅 & 매일 체크리스트 (무료 PDF)\n"
    "가입·첫 대화 3단계 → 아침 5분 AI 지시문 5줄 → 주의사항 3가지, A4 1장 요약 📄\n"
    + PDF_DIRECT
)

promos = [
    {"id": "wp-title", "label": "워드프레스 제목", "kind": "text", "text": WP_TITLE},
    {"id": "wp-body", "label": "워드프레스 본문(HTML)", "kind": "html", "html": WP_HTML, "plain": WP_PLAIN},
    {"id": "threads", "label": "스레드", "kind": "text", "text": THREADS_TEXT},
    {"id": "insta", "label": "인스타 캡션", "kind": "text", "text": INSTA_TEXT},
    {"id": "x", "label": "X (트위터)", "kind": "text", "text": X_TEXT},
]

# ── 페이지 조립 ─────────────────────────────────────────────────────────────
tpl = open(TPL, encoding="utf-8").read()
head = tpl[:tpl.index("</head>")] + "</head>\n"
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="2026년 12월 21일(월) 쇼다마 기초 자료 1탄 — 초보 셀러 AI 비서 첫 세팅 &amp; 매일 체크리스트 PDF와 공개 게시판 안내 글·외부 채널 홍보 문구를 원클릭으로 복사·저장하는 페이지">',
              head, count=1)
head = re.sub(r'<title>[^<]*</title>',
              '<title>📋 쇼다마 기초 자료 1탄 원클릭 복붙 · 12월 21일 (월) · 콩이 비서실</title>',
              head, count=1)

extra_css = """
  .promo-card { margin-top: 14px; padding: 18px 18px 14px; background: var(--card); border: 1px solid var(--border); border-radius: 16px; box-shadow: var(--shadow); }
  .promo-card h2 { margin: 0; font-size: 18px; font-weight: 800; letter-spacing: -0.01em; }
  .promo-card .psub { margin: 5px 0 0; font-size: 13px; color: var(--text-sub); line-height: 1.65; }
  .promo-block { margin-top: 12px; padding: 12px 13px; border: 1px solid var(--border); border-radius: 12px; background: #f9fafb; }
  .promo-block .pb-head { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
  .promo-block .pb-label { font-size: 13.5px; font-weight: 800; color: #111827; }
  .promo-block pre { margin: 9px 0 0; padding: 10px 11px; background: #fff; border: 1px solid var(--border); border-radius: 9px; font-family: inherit; font-size: 13px; line-height: 1.65; white-space: pre-wrap; word-break: break-all; color: #141414; user-select: text; }
  .url-box { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin-top: 12px; padding: 12px 13px; border: 1px dashed #93c5fd; border-radius: 12px; background: #eff6ff; }
  .url-box .url-text { flex: 1 1 320px; font-size: 12.5px; font-weight: 700; color: #1d4ed8; word-break: break-all; user-select: text; }
"""
assert "  @media print {" in head
head = head.replace("  @media print {", extra_css + "\n  @media print {", 1)

TITLE_ESC = esc(TITLE)
HINT = ('본문 버튼을 누르면 <strong>본문 19px</strong> · <strong>소제목 24px 굵게 파랑(#0078cb)</strong> · '
        '<strong style="color:#0078cb">지시문 파랑 굵게</strong> · <strong style="color:#e53935">주의 빨강(#e53935) 굵게</strong> · '
        '문단 사이 빈 줄 1줄 · 맨 아래 <strong style="color:#d90429">모집 제목 24px 빨강(#d90429)</strong> + '
        '<strong style="color:#1d4ed8">링크 2개</strong>까지 서식째 복사돼요.')

promo_blocks_html = []
for pr in promos:
    if pr["kind"] == "html":
        body_html = ('<pre>&lt;h2&gt;' + esc(WP_HTML.split('\n')[0][4:-5]) + '... (HTML 원본 그대로 복사)</pre>')
        promo_blocks_html.append(f'''
    <div class="promo-block" id="pb-{pr["id"]}">
      <div class="pb-head">
        <span class="pb-label">{esc(pr["label"])}</span>
        <button class="btn" type="button" data-copy="promo" data-promo="{pr["id"]}">📋 {esc(pr["label"])} 복사</button>
      </div>
      <pre>{esc(pr["plain"])}</pre>
    </div>''')
    else:
        promo_blocks_html.append(f'''
    <div class="promo-block" id="pb-{pr["id"]}">
      <div class="pb-head">
        <span class="pb-label">{esc(pr["label"])}</span>
        <button class="btn" type="button" data-copy="promo" data-promo="{pr["id"]}">📋 {esc(pr["label"])} 복사</button>
      </div>
      <pre>{esc(pr["text"])}</pre>
    </div>''')
promo_blocks_html = "\n".join(promo_blocks_html)

body = f'''
<body>
  <div class="topbar">
    <div class="topbar-in">
      <a href="../">← 콩이 비서실</a>
      <span class="cbtitle">📋 쇼다마 기초 자료 1탄 원클릭 복붙 · 2026년 12월 21일 (월)</span>
    </div>
  </div>

  <div class="wrap">
    <div class="hero">
      <h1>📋 쇼다마 기초 자료 1탄 원클릭 복붙 <span style="font-size:14px;font-weight:700;color:#6b7280">2026년 12월 21일 (월) · 공개 게시판 안내 글 + 외부 채널 홍보 문구 · PC용</span></h1>
      <p class="sub">쇼다마 카페 비수강생·일반 회원도 받아볼 수 있는 <b>기초 자료 1탄</b> 「초보 셀러 AI 비서 첫 세팅 &amp; 매일 체크리스트」 PDF와 공개 게시판 안내 글, 그리고 워드프레스·스레드·인스타·X용 홍보 문구 세트까지 한 페이지에 담았어요.</p>
      <div class="howto">
        <ol>
          <li><b>카페 글쓰기</b>를 열고 위에서 <b>게시판</b>을 <b>AI 에이전트 활용 꿀팁🚀</b>(전체 공개)로 고릅니다.</li>
          <li><b>📋 제목 복사</b> → 제목 칸에 <kbd>Ctrl</kbd>+<kbd>V</kbd></li>
          <li><b>📋 본문 서식 그대로 복사</b> → 본문 칸에 <kbd>Ctrl</kbd>+<kbd>V</kbd> (본문 19px · 소제목 24px 파랑, 지시문 파랑, 주의 빨강, 빈 줄까지 그대로. 맨 아래 모집 링크 블록까지 함께)</li>
          <li><b>📁 첨부파일(PDF) 다운로드</b> → PDF(1쪽 · A4)를 받아서 카페 글쓰기에서 <b>파일 첨부</b>로 올리세요.</li>
          <li>외부 채널(워드프레스·스레드·인스타·X)에는 아래 <b>📣 홍보 문구 세트</b>에서 복사해 쓰시면 돼요.</li>
        </ol>
      </div>
    </div>

  <section class="art" id="art-{ART_ID}" aria-labelledby="ttl-{ART_ID}">
    <div class="art-head">
      <span class="num">1</span>
      <span class="cafe">쇼다마 카페</span>
      <span class="host">cafe.naver.com/emshow</span>
    </div>

    <div class="board-row">
      <span class="board-label">게시판</span>
      <strong class="board-name">AI 에이전트 활용 꿀팁🚀</strong> · <span class="vis">전체 공개 · 기초 자료 1탄</span>
    </div>

    <div class="title-row">
      <p class="title-text" id="ttl-{ART_ID}">{TITLE_ESC}</p>
      <button class="btn btn-copy" type="button" data-copy="title" data-art="{ART_ID}">📋 제목 복사</button>
    </div>

    <div class="actions">
      <button class="btn btn-primary btn-big" type="button" data-copy="body" data-art="{ART_ID}">📋 본문 서식 그대로 복사</button>
    </div>

    <div class="cover-row attach-row">
      <div class="file-badge" aria-hidden="true"><b>PDF</b><span>1쪽 · A4</span></div>
      <div class="cover-info">
        <p class="cover-label">📁 기초 자료 1탄 · PDF · 1쪽</p>
        <p class="cover-name">{esc(PDF_NAME)}</p>
        <a class="btn btn-pdf btn-big" href="{PDF_HREF}" download="{PDF_NAME}" data-save-file="{ART_ID}">📁 첨부파일(PDF) 다운로드</a>
        <p class="cover-note">버튼을 누르면 PDF 파일이 바로 저장돼요. 카페 글쓰기에서 파일 첨부로 올려 주세요. · AI 비서 첫 세팅 3단계 + 매일 아침 5분 지시문 5줄 + 주의사항 3가지 + 모집 링크</p>
      </div>
    </div>

    <p class="hint">{HINT}</p>

    <div class="tags-row">
      <span class="tags-label">🔎 참고 키워드</span>
      <span class="tags-text">{TAGS}</span>
    </div>

    <details class="preview">
      <summary>👁 본문 미리보기 (서식 그대로 보기)</summary>
      <div class="pv-body">{html_body}</div>
    </details>

    <div class="rich-src" id="richsrc-{ART_ID}" aria-hidden="true">{html_body}</div>
  </section>

  <section class="promo-card" id="promo-set">
    <h2>📣 외부 채널 홍보 문구 세트 — 워드프레스 · 스레드 · 인스타 · X</h2>
    <p class="psub">무료 배포 리드 마그넷으로 바로 복붙해 쓰는 짧은 문구 1세트예요. PDF 직접 다운로드 URL이 모두 들어 있어요. (공개용 문구라 특정 서비스 이름은 넣지 않았습니다.)</p>
{promo_blocks_html}
    <div class="url-box">
      <span class="url-text">🔗 {esc(PDF_DIRECT)}</span>
      <button class="btn" type="button" data-copy="promo" data-promo="pdf-url">📋 다운로드 URL 복사</button>
    </div>
  </section>

  <footer>
    2026-12-21 (월) · 쇼다마 기초 자료 1탄 · 원클릭 복붙 페이지 · 콩이 비서실
  </footer>
  </div>

  <div id="toast" role="status" aria-live="polite"></div>

  <script id="copy-data" type="application/json">{json.dumps({"date": "2026-12-21", "slot": "기초 자료 1탄", "articles": [{"id": ART_ID, "n": "1", "cafe": "쇼다마 카페", "cafeHost": "cafe.naver.com/emshow", "cafeUrl": "https://cafe.naver.com/emshow", "board": "AI 에이전트 활용 꿀팁🚀", "visibility": "전체 공개 · 기초 자료 1탄", "title": TITLE, "tags": TAGS, "pdf": PDF_REL, "pdfName": PDF_NAME, "pdfDirect": PDF_DIRECT, "html": html_body, "plain": plain_body}], "promos": {p["id"]: ({"kind": "html", "html": p["html"], "plain": p["plain"]} if p["kind"] == "html" else {"kind": "text", "text": p["text"]}) for p in promos} | {"pdf-url": {"kind": "text", "text": PDF_DIRECT}}}, ensure_ascii=False)}</script>

  <script>
  (function () {{
    "use strict";
    var DATA = JSON.parse(document.getElementById('copy-data').textContent);
    var ART = {{}};
    DATA.articles.forEach(function (a) {{ ART[a.id] = a; }});
    var PROMO = DATA.promos || {{}};

    function copyText(text) {{
      if (navigator.clipboard && navigator.clipboard.writeText && window.isSecureContext) {{
        return navigator.clipboard.writeText(text);
      }}
      return new Promise(function (resolve, reject) {{
        var ta = document.createElement('textarea');
        ta.value = text;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.top = '-1000px';
        document.body.appendChild(ta);
        ta.select();
        try {{ document.execCommand('copy'); resolve(); }} catch (e) {{ reject(e); }}
        document.body.removeChild(ta);
      }});
    }}

    var toastTimer;
    function toast(msg) {{
      var t = document.getElementById('toast');
      t.textContent = msg;
      t.classList.add('on');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(function () {{ t.classList.remove('on'); }}, 2100);
    }}

    function flash(btn, label) {{
      if (!btn.getAttribute('data-label')) btn.setAttribute('data-label', btn.textContent);
      btn.classList.add('done');
      btn.textContent = label || '✅ 복사 완료!';
      clearTimeout(btn._t);
      btn._t = setTimeout(function () {{
        btn.classList.remove('done');
        btn.textContent = btn.getAttribute('data-label');
      }}, 2000);
    }}

    function saveFile(link, btn, icon, okLabel) {{
      var url = link.getAttribute('href');
      var name = link.getAttribute('download') || 'file';
      function trigger(downloadUrl, revoke) {{
        var a = document.createElement('a');
        a.href = downloadUrl;
        a.download = name;
        a.rel = 'noopener';
        a.style.display = 'none';
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        if (revoke) setTimeout(function () {{ URL.revokeObjectURL(downloadUrl); }}, 4000);
      }}
      function ok() {{
        flash(btn, okLabel);
        toast(icon + ' 저장 완료 — 다운로드 폴더의 ' + name + ' 파일을 확인하세요');
      }}
      if (!window.fetch || !window.URL || !URL.createObjectURL) {{
        try {{ trigger(url, false); ok(); }} catch (e) {{ link.click(); }}
        return;
      }}
      fetch(url).then(function (res) {{
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.blob();
      }}).then(function (blob) {{
        var obj = URL.createObjectURL(blob);
        trigger(obj, true);
        ok();
      }}).catch(function () {{
        try {{
          trigger(url, false);
          ok();
        }} catch (e) {{
          toast('저장이 막혔어요. 버튼을 길게 눌러 새 탭으로 열어 저장해 주세요');
        }}
      }});
    }}

    function copyRichHtml(html, plain, btn, okMsg) {{
      function ok() {{
        flash(btn);
        toast(okMsg);
      }}
      if (window.ClipboardItem && navigator.clipboard && navigator.clipboard.write && window.isSecureContext) {{
        try {{
          var item = new ClipboardItem({{
            'text/html': new Blob([html], {{ type: 'text/html' }}),
            'text/plain': new Blob([plain], {{ type: 'text/plain' }})
          }});
          navigator.clipboard.write([item]).then(ok, function () {{
            copyText(plain).then(ok).catch(function () {{ toast('복사가 막혔어요. 글자를 직접 선택해 복사해 주세요'); }});
          }});
          return;
        }} catch (e) {{ /* 아래 폴백 */ }}
      }}
      copyText(plain).then(ok).catch(function () {{ toast('복사가 막혔어요. 글자를 직접 선택해 복사해 주세요'); }});
    }}

    function copyRich(a, btn) {{
      var html = a.html, plain = a.plain;
      function ok() {{
        flash(btn);
        toast('✨ 본문 서식째 복사 완료 — 카페 본문에 Ctrl+V 하세요');
      }}
      function legacy() {{
        var src = document.getElementById('richsrc-' + a.id);
        var done = false;
        if (src) {{
          try {{
            var range = document.createRange();
            range.selectNodeContents(src);
            var sel = window.getSelection();
            sel.removeAllRanges();
            sel.addRange(range);
            done = document.execCommand('copy');
            sel.removeAllRanges();
          }} catch (e) {{ done = false; }}
        }}
        if (done) ok();
        else toast('복사가 막혔어요. 본문 미리보기를 펼쳐 직접 선택해 복사해 주세요');
      }}
      if (window.ClipboardItem && navigator.clipboard && navigator.clipboard.write && window.isSecureContext) {{
        try {{
          var item = new ClipboardItem({{
            'text/html': new Blob([html], {{ type: 'text/html' }}),
            'text/plain': new Blob([plain], {{ type: 'text/plain' }})
          }});
          navigator.clipboard.write([item]).then(ok, legacy);
          return;
        }} catch (e) {{ /* 아래 폴백으로 */ }}
      }}
      legacy();
    }}

    document.addEventListener('click', function (e) {{
      var fileLink = e.target.closest('a[data-save-file]');
      if (fileLink) {{
        e.preventDefault();
        saveFile(fileLink, fileLink, '📁', '✅ 다운로드 완료!');
        return;
      }}
      var btn = e.target.closest('button[data-copy]');
      if (!btn) return;
      var kind = btn.getAttribute('data-copy');
      if (kind === 'promo') {{
        var pr = PROMO[btn.getAttribute('data-promo')];
        if (!pr) return;
        if (pr.kind === 'html') {{
          copyRichHtml(pr.html, pr.plain, btn, '✨ HTML 서식째 복사 완료 — 워드프레스에 붙여넣으세요');
        }} else {{
          copyText(pr.text).then(function () {{
            flash(btn);
            toast('📋 복사 완료 — 바로 붙여넣으세요');
          }}).catch(function () {{ toast('복사가 막혔어요. 글자를 직접 선택해 복사해 주세요'); }});
        }}
        return;
      }}
      var a = ART[btn.getAttribute('data-art')];
      if (!a) return;
      if (kind === 'body') {{ copyRich(a, btn); return; }}
      var text = kind === 'title' ? a.title : a.tags;
      copyText(text).then(function () {{
        flash(btn);
        toast(kind === 'title' ? '📋 제목 복사 완료 — 제목 칸에 Ctrl+V 하세요' : '🏷️ 태그 복사 완료 — 태그 칸에 Ctrl+V 하세요');
      }}).catch(function () {{
        toast('복사가 막혔어요. 글자를 직접 선택해 복사해 주세요');
      }});
    }});
  }})();
  </script>
</body>
</html>
'''

open(OUT, "w", encoding="utf-8").write(head + body)
print("wrote", OUT, os.path.getsize(OUT))
