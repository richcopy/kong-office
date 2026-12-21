#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 쇼다마 기초 자료 1탄 — 초보 셀러 AI 비서 첫 세팅 & 매일 체크리스트 (A4 1쪽)"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer,
                                Table, TableStyle, KeepTogether)

FONTS = "/workspace/fonts"
pdfmetrics.registerFont(TTFont("KR", os.path.join(FONTS, "NotoSansKR-Regular.ttf")))
pdfmetrics.registerFont(TTFont("KR-M", os.path.join(FONTS, "NotoSansKR-Medium.ttf")))
pdfmetrics.registerFont(TTFont("KR-B", os.path.join(FONTS, "NotoSansKR-Bold.ttf")))

PDF_NAME = "초보-셀러-AI-비서-첫-세팅-체크리스트.pdf"
OUTS = [
    "/workspace/work/kong-office-pv1219/pv/assets/2026-12-21-starter-kit/" + PDF_NAME,
    "/workspace/downloads/" + PDF_NAME,
]

NAVY = colors.HexColor("#0F2540")
BLUE = colors.HexColor("#0078CB")
BLUE_SOFT = colors.HexColor("#E8F3FD")
BLUE_LINE = colors.HexColor("#B7DBF8")
RED = colors.HexColor("#E53935")
RED_SOFT = colors.HexColor("#FFF1F1")
GREEN = colors.HexColor("#12805C")
GREEN_SOFT = colors.HexColor("#EAF8F1")
GRAY = colors.HexColor("#556070")
MUTED = colors.HexColor("#8A94A3")
LINE = colors.HexColor("#D6E3F0")
WHITE = colors.white

W, H = A4
ML, MR = 14 * mm, 14 * mm
MT, MB = 15 * mm, 16 * mm
CONTENT_W = W - ML - MR


def st(name, size, leading=None, font="KR", color=NAVY, align=TA_LEFT, space_after=0):
    return ParagraphStyle(name, fontName=font, fontSize=size, leading=leading or size * 1.4,
                          textColor=color, alignment=align, wordWrap="CJK",
                          spaceAfter=space_after)


S_TITLE = st("title", 26, 32, "KR-B", NAVY)
S_SUB = st("sub", 10.2, 14.5, "KR-M", GRAY)
S_H = st("h", 14.6, 19, "KR-B", NAVY)
S_HNUM = st("hnum", 14.6, 19, "KR-B", BLUE)
S_CELL_W = st("cellw", 9.2, 12.5, "KR-B", WHITE)
S_STEP_N = st("stepn", 13.5, 17, "KR-B", BLUE)
S_STEP_H = st("steph", 10.4, 14, "KR-B", NAVY)
S_STEP_B = st("stepb", 8.9, 12.6, "KR", NAVY)
S_PROMPT_H = st("ph", 9.9, 13.2, "KR-B", BLUE)
S_PROMPT = st("prompt", 9.1, 12.8, "KR-M", NAVY)
S_WARN = st("warn", 9.0, 12.9, "KR-M", RED)
S_NOTE = st("note", 8.0, 11.2, "KR", GRAY)
S_LINK = st("lnk", 8.9, 12.4, "KR-B", BLUE)

story = []


def section_title(num, text, color=NAVY):
    t = Table([[Paragraph(num, S_HNUM), Paragraph(text, st("ht", 14.6, 19, "KR-B", color))]],
              colWidths=[8.5 * mm, CONTENT_W - 8.5 * mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    return t


# ── 헤더 ────────────────────────────────────────────────────────────────────
head = Table([[Paragraph("쇼다마 AI 공개 게시판 · 기초 자료 1탄", st("tag", 8.6, 12, "KR-B", WHITE)),
               Paragraph("2026.12.21", st("date", 8.6, 12, "KR-B", colors.HexColor("#F3D9A4"))) ]],
             colWidths=[CONTENT_W * 0.72, CONTENT_W * 0.28])
head.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), NAVY),
    ("ALIGN", (1, 0), (1, 0), "RIGHT"),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING", (0, 0), (0, 0), 9), ("RIGHTPADDING", (1, 0), (1, 0), 9),
    ("TOPPADDING", (0, 0), (-1, -1), 4.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
]))
story.append(head)
story.append(Spacer(1, 5 * mm))

story.append(Paragraph("초보 셀러 AI 비서 <font color='#0078CB'>첫 세팅</font> &amp; <font color='#0078CB'>매일 체크리스트</font>", S_TITLE))
story.append(Spacer(1, 1.5 * mm))
story.append(Paragraph("가입·첫 대화 3단계 → 매일 아침 5분 AI 지시문 5줄 → 꼭 지킬 주의사항 3가지 · 1장 요약", S_SUB))
story.append(Spacer(1, 5 * mm))

# ── 1. 첫 세팅 3단계 ────────────────────────────────────────────────────────
story.append(section_title("1", "AI 비서 첫 세팅 — 3단계면 끝"))
story.append(Spacer(1, 2.2 * mm))

steps = [
    ("①", "가입하기 (1분)",
     "무료 AI 비서 앱(예: ChatGPT·제미나이·클로드 중 하나)을 열고<br/>구글·이메일 계정으로 간단히 가입합니다.<br/>휴대폰 앱이 편하면 앱으로, PC면 브라우저로 엽니다."),
    ("②", "첫 대화 (내 상황 알려 주기)",
     "채팅창에 내 상황을 한 번에 적어 줍니다.<br/><font color='#0078CB'><b>“나는 [○○]을 파는 초보 셀러야.<br/>답은 짧고 쉽게, 한 번에 하나씩 해 줘.”</b></font>"),
    ("③", "내 규칙 저장 (매일 쓰기)",
     "매일 쓰는 지시문 1개를 메모에 저장해 두고,<br/>[ ] 안 숫자만 내 상품으로 바꿔 다시 씁니다.<br/>같은 요청은 다음 날에도 그대로 쓸 수 있어요."),
]
cells = []
for n, h, b in steps:
    inner = Table([[Paragraph(n, S_STEP_N), Paragraph(h, S_STEP_H)],
                   [Paragraph(b, S_STEP_B), ""]],
                  colWidths=[9 * mm, CONTENT_W / 3 - 9 * mm - 4 * mm])
    inner.setStyle(TableStyle([
        ("SPAN", (0, 1), (1, 1)),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    cells.append(inner)
t_steps = Table([cells], colWidths=[CONTENT_W / 3] * 3)
t_steps.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), BLUE_SOFT),
    ("BOX", (0, 0), (-1, -1), 0.8, BLUE_LINE),
    ("INNERGRID", (0, 0), (-1, -1), 0.6, WHITE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ("TOPPADDING", (0, 0), (-1, -1), 6.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6.5),
]))
story.append(t_steps)
story.append(Spacer(1, 5 * mm))

# ── 2. 매일 아침 5분 루틴 — 지시문 5줄 ─────────────────────────────────────
story.append(section_title("2", "매일 아침 5분 루틴 — 그대로 복사하는 AI 지시문 5줄"))
story.append(Spacer(1, 2.2 * mm))

prompts = [
    ("①", "아침 일정 정리", "“오늘 날짜와 요일을 알려 줘. 오늘 내가 챙길 일 3가지를 우선순위로 정리해 줘. 내 상황: [오늘 할 일 붙여넣기]”"),
    ("②", "재고 점검", "“아래 재고 목록에서 5개 이하로 남은 상품만 뽑아 품절 위험 순으로 표로 정리해 줘. [재고 목록 붙여넣기]”"),
    ("③", "고객 문의 답장", "“고객 문의에 답할 정중한 답장 초안을 짧게·자세히 2개 써 줘. 문의: [문의 내용 붙여넣기]”"),
    ("④", "오늘 콘텐츠 1개", "“내 상품 [상품명]으로 블로그·SNS에 올릴 짧은 글 1개, 제목 후보 3개, 해시태그 5개를 써 줘.”"),
    ("⑤", "하루 마감 정리", "“오늘 한 일을 3줄로 정리하고, 내일 아침에 먼저 할 일 1가지를 알려 줘.”"),
]
for num, name, text in prompts:
    top = Table([[Paragraph(num + " " + name, S_PROMPT_H),
                  Paragraph("매일 아침 1개씩 · 총 5분", st("pw", 7.8, 10.5, "KR", GRAY))]],
                colWidths=[CONTENT_W * 0.5, CONTENT_W * 0.5])
    top.setStyle(TableStyle([
        ("ALIGN", (1, 0), (1, 0), "RIGHT"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.5),
    ]))
    box = Table([[Paragraph(text, S_PROMPT)]], colWidths=[CONTENT_W])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BLUE_SOFT),
        ("BOX", (0, 0), (-1, -1), 0.9, BLUE_LINE),
        ("LINEBEFORE", (0, 0), (0, 0), 3, BLUE),
        ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 4.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.2),
    ]))
    story.append(KeepTogether([top, box, Spacer(1, 1.9 * mm)]))

story.append(Spacer(1, 2.2 * mm))

# ── 3. 주의사항 3가지 ───────────────────────────────────────────────────────
story.append(section_title("3", "꼭 지킬 주의사항 3가지", color=RED))
story.append(Spacer(1, 1.8 * mm))
warn_lines = [
    "<b>①</b> 고객 이름·전화번호·주소·계좌 같은 개인정보는 AI에 넣지 마세요. 대화 내용은 저장될 수 있습니다.",
    "<b>②</b> 가격·마진·인증·법률 같은 숫자와 규정은 AI 답을 초안으로만 쓰고, 반드시 내가 한 번 더 확인하세요.",
    "<b>③</b> AI가 쓴 문구를 그대로 올리지 말고, 내 상품·내 경험을 한 줄 넣어 내 말투로 다듬으세요.",
]
wt = Table([[Paragraph(t, S_WARN)] for t in warn_lines], colWidths=[CONTENT_W])
wt.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), RED_SOFT),
    ("BOX", (0, 0), (-1, -1), 0.9, colors.HexColor("#F5B8B6")),
    ("LINEBEFORE", (0, 0), (0, -1), 3, RED),
    ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
    ("TOPPADDING", (0, 0), (-1, -1), 2.8), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8),
]))
story.append(wt)
story.append(Spacer(1, 4.2 * mm))

# ── 체크리스트 한 줄 (매일 아침 체크) ──────────────────────────────────────
chk = Table([[Paragraph("<b>매일 아침 체크</b>", st("ckh", 9.4, 13, "KR-B", GREEN)),
              Paragraph("□ ① 일정 정리  &nbsp; □ ② 재고 점검  &nbsp; □ ③ 문의 답장  &nbsp; □ ④ 콘텐츠 1개  &nbsp; □ ⑤ 하루 마감", st("ckb", 9.0, 12.8, "KR-M", NAVY))]],
            colWidths=[CONTENT_W * 0.2, CONTENT_W * 0.8])
chk.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), GREEN_SOFT),
    ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#B7E4D0")),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ("TOPPADDING", (0, 0), (-1, -1), 5.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5.5),
]))
story.append(chk)
story.append(Spacer(1, 4.2 * mm))

# ── 링크 박스 ───────────────────────────────────────────────────────────────
links = Table([
    [Paragraph("2027년 NEW 쇼다마+AI 1기 모집", st("l1", 10.2, 14, "KR-B", colors.HexColor("#D90429"))),
     Paragraph("2027년 NEW 쇼다마+AI 카카오톡 상담", st("l2", 10.2, 14, "KR-B", colors.HexColor("#D90429")))],
    [Paragraph("<link href='https://vo.la/6uSLMq' color='#1D4ED8'><b>https://vo.la/6uSLMq</b></link>", st("lu1", 11.5, 15, "KR-B", colors.HexColor("#1D4ED8"), TA_CENTER)),
     Paragraph("<link href='https://vo.la/RM3KWQ' color='#1D4ED8'><b>https://vo.la/RM3KWQ</b></link>", st("lu2", 11.5, 15, "KR-B", colors.HexColor("#1D4ED8"), TA_CENTER))],
], colWidths=[CONTENT_W / 2, CONTENT_W / 2])
links.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EFF6FF")),
    ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#BFDBFE")),
    ("INNERGRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#DBEAFE")),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, 0), 5.5), ("BOTTOMPADDING", (0, 0), (-1, 0), 1.0),
    ("TOPPADDING", (0, 1), (-1, 1), 0.5), ("BOTTOMPADDING", (0, 1), (-1, 1), 5.5),
]))
story.append(links)
story.append(Spacer(1, 2.0 * mm))
story.append(Paragraph("※ 쇼다마 AI 공개 게시판 기초 자료 1탄 · 2탄은 마진·수수료 계산기 예정. AI 답은 초안이니 최종 결정과 검산은 내가 합니다.", S_NOTE))


def on_page(canv, doc):
    canv.saveState()
    canv.setFillColor(NAVY)
    canv.rect(0, H - 8 * mm, W, 8 * mm, stroke=0, fill=1)
    canv.setFillColor(WHITE)
    canv.setFont("KR-B", 8)
    canv.drawString(ML, H - 5.6 * mm, "초보 셀러 AI 비서 첫 세팅 & 매일 체크리스트")
    canv.setFillColor(colors.HexColor("#F3D9A4"))
    canv.drawRightString(W - MR, H - 5.6 * mm, "쇼다마 · 이맛쇼  |  기초 자료 1탄")
    canv.setStrokeColor(LINE)
    canv.setLineWidth(0.6)
    canv.line(ML, 11.5 * mm, W - MR, 11.5 * mm)
    canv.setFont("KR", 7.4)
    canv.setFillColor(MUTED)
    canv.drawString(ML, 7.5 * mm, "쇼다마 AI 공개 게시판  ·  2026.12.21  ·  초보셀러 · 온라인셀러 · 쇼핑몰자동화 · AI비서")
    canv.drawRightString(W - MR, 7.5 * mm, "1 / 1")
    canv.restoreState()


import shutil
os.makedirs(os.path.dirname(OUTS[0]), exist_ok=True)
os.makedirs(os.path.dirname(OUTS[1]), exist_ok=True)
doc = BaseDocTemplate(OUTS[0], pagesize=A4, leftMargin=ML, rightMargin=MR,
                      topMargin=MT, bottomMargin=MB,
                      title="초보 셀러 AI 비서 첫 세팅 & 매일 체크리스트",
                      author="쇼다마 · 이맛쇼",
                      subject="쇼다마 기초 자료 1탄 — 초보 셀러 AI 비서 첫 세팅 & 매일 아침 5분 루틴 체크리스트")
frame = Frame(ML, MB, CONTENT_W, H - MT - MB, id="body",
              leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=on_page)])
doc.build(story)
shutil.copyfile(OUTS[0], OUTS[1])
print("wrote", OUTS[0], os.path.getsize(OUTS[0]))
print("wrote", OUTS[1], os.path.getsize(OUTS[1]))
