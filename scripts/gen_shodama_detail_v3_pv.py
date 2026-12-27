# -*- coding: utf-8 -*-
"""쇼다마 상세페이지 v3(17장) 모바일 확인·저장 페이지 생성 → kong-office/pv/shodama-detail-v3.html"""
import hashlib
import html
import json
from pathlib import Path
from PIL import Image

ROOT = Path("/workspace")
SRC = ROOT / "downloads" / "shodama-detail-2027-ai-v3"
REPO = ROOT / "kong-office" if (ROOT / "kong-office" / ".git").exists() else ROOT / "dashboards" / "kong-office"
PV = REPO / "pv"
ASSET_REL = "assets/2026-12-20/shodama-detail-v3"
ASSET_DIR = PV / ASSET_REL


def cache_bust(p: Path) -> str:
    """파일 내용 해시(md5 앞 8자) 기반 캐시버스터 — 파일이 바뀔 때만 URL이 달라진다."""
    return hashlib.md5(p.read_bytes()).hexdigest()[:8]


def asset_url(rel: str, p: Path) -> str:
    return f"{rel}?v={cache_bust(p)}"


PREVIEW_NAME = "00-전체-미리보기.jpg"
PREVIEW_URL = asset_url(f"{ASSET_REL}/{PREVIEW_NAME}", ASSET_DIR / PREVIEW_NAME)
TEXT_NAME = "카페-복붙용-텍스트.txt"
TEXT_URL = asset_url(f"{ASSET_REL}/{TEXT_NAME}", ASSET_DIR / TEXT_NAME)

PAGES = [
    ("01-히어로.png", "히어로", "v3.4.8 개강 일정 표 제목 정리 — '2027년 1월 개강 · 다섯 개 반 일정' → '2027년 1월 개강 일정'(16번 제목과 통일 · 안내 문구와 한 줄에 들어가 860×1811, -38px) · v3.4.7 1줄 캡슐 리본 신설 — 주황 얼리버드 배너 바로 위 '2027년 1월, 가격은 그대로 · 커리큘럼과 AI 시스템은 더 업그레이드!' (24px · nowrap) · v3.4.5 주황 얼리버드 배너 1줄 정리 — 왼쪽 검은 배지(얼리버드 20만 원 할인) 삭제 · '12월 31일(목) 마감' + 노란 배지 '↓20만 원 할인' 한 줄(좌우 균형 · fb-main 46px) · 잔여석 알약(서울 (토) 1석 · 부산 (일) 마감 · 부산 (월) 1석 · 김포 (수) 1석 · 온라인 LIVE (목) 모집 중) · 1월 5개 반 일정(김포반(수) 1/13 · 온라인 실시간 LIVE반(목) 1/14) · 반별 장소(여의도·서면역·구래역)"),
    ("02-왜-AI-자동화-문제와-해결.png", "왜 AI 자동화 — 문제와 해결", "문제 3가지 → 그래서, 순서를 바꿨습니다(4단계)"),
    ("03-AI-에이전트-업무시간-비교.png", "2027 · AI 에이전트와 업무 시간", "피클(Pickle)·뮤즈(Muse) 캐릭터 카드 · AI 세팅 전 vs 후 하루 업무 시간 비교표 · 신뢰 바"),
    ("04-강사-실제-매출-인증.png", "강사 실제 매출 인증", "직강 현장 · 쿠팡 이번 달 1억 5,778만 원 · 스마트스토어 정산 · 요약 카드 3"),
    ("05-실제-판매상품-공개-유튜브.png", "실제 판매 상품 공개 · 유튜브", "실제 판매 중인 상품 가감 없이 공개(수강생 후기) + 유튜브 채널 '이맛쇼' 대형 배너(실제 쇼츠 2컷) + 면책 주석"),
    ("06-수강생-실제-후기.png", "수강생 실제 후기 × 매출 인증 (짝 배치)", "v3.4.5 수강생 A — 아바타 남성으로 교체 · 태그 '40대 여성' → '40대 남성' (원문 후기·매출·날짜 동일) — 캡처 바로 위 네이비 매출 헤드라인 밴드(수강생 A 월 매출 2억 달성 · 174,220,320원 · 광고 수익률(ROAS) 835.31% / 수강생 B 월 매출 1억 달성 · 90,332,230원 · 광고 수익률(ROAS) 862.84% · 전환율 14.43%) + 캡처 풀폭(수강생 B는 핵심 4칸 확대 크롭 2×2) + 바로 아래 같은 수강생 후기(컴팩트 · A 40대 남성 · B 50대 남성) — 실제 매출 인증 배지 · ↓ 같은 수강생이 남긴 후기 필 · 원형 일러스트 아바타"),
    ("07-수강생-매출-인증.png", "수강생 매출 인증 (C·D 실제 카페 후기 짝 배치)", "v3.4.5 하단 '최근 수강생 후기' 박스 삭제 — 매출 인증 요약 카드 4(A·B·C·D) + 수강생 C 밴드(월 매출 5천만 원 · 49,895,650원 · 판매 1,393개) → 상단 2칸 확대 크롭 + 일별 매출 그래프 → ↓ 같은 수강생이 남긴 후기 · 실제 카페 후기 원문(쇼다마 5기 · 2025.09.03 · cafe.naver.com/emshow/1674 · v3.4.6 여성 아바타 avatar-a) + 주석(캡처·후기는 동일 회원의 시점별 인증) · 수강생 D 밴드(3개월 만에 0 → 6천만 원) → 3개월 매출 그래프 원본 → ↓ 같은 수강생이 남긴 후기 · 실제 카페 후기 원문(40대 경단녀 · 1기 · 2025.02.17 · cafe.naver.com/emshow/698 · 여성 아바타 avatar-d) + 고지"),
    ("08-이맛쇼-강의-차별점.png", "이맛쇼 강의 차별점", "실제 수업 현장 4컷 + 수강인원 안내(서울반·부산반·김포반 각 5명) + 타 강의 vs 쇼다마 비교표"),
    ("09-수업-종료후-무한코칭.png", "수업 종료 후 무한 코칭", "v3.4.5 주황 얼리버드 배너 1줄 정리 — 검은 배지 삭제 · '12월 31일(목)까지 신청 시' + 노란 배지 '↓20만 원 할인' 한 줄(fb-main 40px) · 가격 3종(오프라인 실전반 · 온라인 실시간 LIVE 반 · VOD 단독반)"),
    ("10-AI-자동화-4대-핵심.png", "AI 자동화 4대 핵심", "소싱 · 상세페이지 · 로켓그로스·광고 · 운영 자동화 + 피클·뮤즈 AI 에이전트 스트립"),
    ("11-4주-커리큘럼-로드맵.png", "4주 커리큘럼 로드맵", "W1~W4 (1열 목록 · 피클·뮤즈 AI 에이전트 · 당근 카페 추가 수익화 포함) + 당근 카페 × AI 자동화 파이프라인 카드"),
    ("12-수강생-전용-혜택-1.png", "수강생 전용 혜택 ① (01~04)", "3PL 택배 1,950원 · 이우시장 현지 에이전시 · 이우시장 상품 100선 · 키워드 리스트 TOP 100"),
    ("13-수강생-전용-혜택-2.png", "수강생 전용 혜택 ② (05~08)", "통합관리 자동화 · VOD 16시간+300페이지 · 디자이너·변리사·세무사 · 무한 코칭 + AI 자동화 1기 배너"),
    ("14-추천-비추천-FAQ.png", "추천 · FAQ", "v3.4.6 '이런 분은 정중히 사양합니다' 빨간 박스 완전 삭제 — '이런 분께 추천합니다' 초록 박스 1열 단독 확장(패딩·줄간격·글자 확대) + 자주 묻는 질문 5개"),
    ("15-얼리버드-쿠폰-수강유형.png", "EARLY BIRD COUPON · 수강 유형", "v3.4.7 상단 헤드라인 교체 — '2027년 1월, 가격은 그대로' / '더 업그레이드된 커리큘럼과' / 'AI 시스템으로 시작합니다' (어절 단위 3줄 · 파랑→초록 그라데이션) + EARLY BIRD COUPON 티켓(20만 원 즉시 할인 · 스텁 '정가에서 20만 원 할인' · 12.31(목) 마감) + 수강유형 3종(오프라인 실전반 · 온라인 실시간 LIVE 반(목 19:30~22:30) · VOD 단독반 — 3장 모두 제목 → 정가 취소선 → 할인가 + ↓20만 원 할인 배지 한 줄 왼쪽 정렬 v3.4.2) + 장소 서울 여의도·부산 서면역·김포 구래역"),
    ("16-개강일정-장소-신청안내.png", "개강 일정 · 장소 · 신청 안내", "2027년 1월 5개 반 전체 날짜(온라인 LIVE반 목요일 19:30~22:30 · 1/14, 21, 28, 2/4) · 잔여석(김포반(수) 1/13 잔여 1석 · 부산반(일) 1/10 마감) · 오프라인 강의 장소 3칸(서울 여의도 / 부산 서면역 / 김포 구래역) · 1:1 코칭 별도 문의 · 신청 3단계"),
    ("17-강사한마디-마무리-CTA.png", "강사 한마디 · 마무리 CTA", "강사 한마디(얼굴 사진 카드) + 마무리 CTA(얼리버드 12월 31일(목) · 카톡 신청 버튼)"),
]

# 복붙 텍스트에서 제목(안)·본문 추출
txt = (SRC / "카페-복붙용-텍스트.txt").read_text(encoding="utf-8")
title = txt.split("\n## 제목(안)\n", 1)[1].split("\n## 본문\n", 1)[0].strip()
body = txt.split("\n## 본문\n", 1)[1].split("\n## 이미지 넣는 자리", 1)[0].strip()
assert body.startswith("■"), body[:40]
assert "이미지 01~17" not in body[:80], body[:80]

cards = []
for i, (fname, label, desc) in enumerate(PAGES, 1):
    p = ASSET_DIR / fname
    w, h = Image.open(p).size
    url = asset_url(f"{ASSET_REL}/{fname}", p)
    alt = html.escape(f"{i:02d} {label}")
    cards.append(f"""
  <section class="shotcard" id="p{i:02d}">
    <div class="cardhead">
      <span class="num">{i:02d}</span>
      <div class="cardttl"><h2>{html.escape(label)}</h2><p>{html.escape(desc)}</p></div>
      <span class="dim">{w}×{h}</span>
    </div>
    <a class="pic" href="{url}" target="_blank" rel="noopener" aria-label="{alt} 원본 보기">
      <img src="{url}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt}">
    </a>
    <div class="cardbtns">
      <a class="btn btn-save" href="{url}" download="{html.escape(fname)}" data-save-img data-order="{i}">💾 이 이미지 저장</a>
      <a class="btn" href="{url}" target="_blank" rel="noopener">🔍 원본 보기</a>
    </div>
  </section>""")

data_json = json.dumps({"title": title, "body": body}, ensure_ascii=False).replace("</", "<\\/")

page = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0a1e44">
<meta name="robots" content="noindex">
<meta name="description" content="쇼다마 2027 NEW · AI 자동화 1기 상세페이지 v3.4.8 모바일 확장판 17장을 휴대폰에서 훑어보고 한 장씩 바로 저장하는 페이지">
<title>🖼️ 쇼다마 상세페이지 v3 (17장) 모바일 확인·저장 · 콩이 비서실</title>
<style>
  :root {{
    --bg:#eef2f8; --card:#ffffff; --text:#0b1730; --sub:#5b6b85; --line:#dbe4f1;
    --navy:#081633; --navy2:#0a1e44; --blue:#2158e8; --mint:#0d8f7e; --lime:#c9ff6e;
    --shadow:0 4px 16px rgba(8,22,51,.08);
  }}
  * {{ box-sizing:border-box; }}
  html {{ -webkit-text-size-adjust:100%; }}
  body {{ margin:0; background:var(--bg); color:var(--text);
    font-family:"Pretendard","Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",-apple-system,BlinkMacSystemFont,system-ui,sans-serif;
    font-size:15px; line-height:1.6; -webkit-font-smoothing:antialiased; }}
  a {{ color:inherit; }}
  .topbar {{ position:sticky; top:0; z-index:30; background:var(--navy); color:#f2f7ff; border-bottom:1px solid rgba(140,180,255,.22); }}
  .topbar-in {{ max-width:820px; margin:0 auto; padding:0 14px; display:flex; align-items:center; gap:12px; height:50px; }}
  .topbar-in a {{ color:#c6d6f0; text-decoration:none; font-size:12.5px; font-weight:700; white-space:nowrap; }}
  .topbar-in a:hover {{ color:#fff; }}
  .topbar-in .cbtitle {{ margin-left:auto; font-size:12.5px; font-weight:800; color:#c9ff6e; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }}
  .wrap {{ max-width:820px; margin:0 auto; padding:0 14px 56px; }}
  .hero {{ padding:18px 2px 2px; }}
  .hero h1 {{ margin:0; font-size:21px; font-weight:900; letter-spacing:-.02em; line-height:1.34; }}
  .hero h1 span {{ display:inline-block; margin-left:4px; font-size:12.5px; font-weight:800; color:var(--blue); background:#e5eeff; border:1px solid #c7daff; border-radius:999px; padding:2px 9px; vertical-align:middle; }}
  .hero .sub {{ margin:7px 0 0; font-size:13.5px; color:var(--sub); }}
  .hero .sub b {{ color:#c1161f; }}
  .chips {{ margin-top:10px; display:flex; flex-wrap:wrap; gap:6px; }}
  .chip {{ display:inline-flex; align-items:center; height:28px; padding:0 10px; border-radius:999px; background:#fff; border:1px solid var(--line); font-size:12.5px; font-weight:800; color:#1b3a6b; }}
  .howto {{ margin:12px 0 0; padding:12px 14px; background:var(--card); border:1px solid var(--line); border-radius:14px; font-size:13.5px; color:#33415c; line-height:1.7; }}
  .howto b {{ color:var(--blue); }}
  .howto ol {{ margin:0; padding-left:19px; }}
  .howto li {{ margin:1px 0; }}
  .herobtns {{ margin-top:12px; display:flex; flex-wrap:wrap; gap:8px; }}
  .hint {{ margin:8px 0 0; font-size:12.5px; color:var(--sub); line-height:1.55; }}
  .hint b {{ color:#0a4bd0; }}
  .btn {{ display:inline-flex; align-items:center; justify-content:center; gap:6px; min-height:44px; padding:0 14px; border-radius:12px; border:1px solid #c9d7ee; background:#fff; color:#14315e; font-family:inherit; font-size:14px; font-weight:800; text-decoration:none; cursor:pointer; -webkit-tap-highlight-color:transparent; }}
  .btn:hover {{ border-color:#9db8e8; }}
  .btn:active {{ transform:translateY(1px); }}
  .btn-primary {{ border:0; background:linear-gradient(90deg,#c9ff6e 0%,#5cf2b5 52%,#4cd9ff 100%); color:#04162b; box-shadow:0 6px 16px rgba(47,107,255,.18); }}
  .btn-save {{ border:0; background:linear-gradient(90deg,#2158e8,#0ea5a0); color:#fff; box-shadow:0 6px 14px rgba(33,88,232,.22); }}
  .btn.done {{ background:#059669 !important; color:#fff !important; border-color:#059669 !important; }}
  .btn[disabled] {{ opacity:.55; cursor:default; }}
  .batchbar {{ position:sticky; top:50px; z-index:20; margin:14px -14px 0; padding:8px 14px; background:#eef2f8; border-bottom:1px solid var(--line); display:flex; align-items:center; gap:8px; }}
  .batchbar .st {{ flex:1; min-width:0; font-size:12.5px; font-weight:700; color:#33415c; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }}
  .batchbar .btn {{ min-height:38px; padding:0 12px; font-size:13px; }}
  .shotcard {{ margin-top:14px; background:var(--card); border:1px solid var(--line); border-radius:18px; box-shadow:var(--shadow); overflow:hidden; }}
  .cardhead {{ display:flex; align-items:flex-start; gap:10px; padding:12px 14px 10px; }}
  .cardhead .num {{ flex:0 0 34px; height:34px; border-radius:11px; display:grid; place-items:center; background:linear-gradient(135deg,#eaf2ff,#e4faf4); border:1px solid #d5e4ff; color:var(--blue); font-weight:900; font-size:14px; }}
  .cardttl {{ flex:1; min-width:0; }}
  .cardttl h2 {{ margin:0; font-size:16px; font-weight:900; letter-spacing:-.02em; line-height:1.3; }}
  .cardttl p {{ margin:2px 0 0; font-size:12.5px; color:var(--sub); line-height:1.45; }}
  .cardhead .dim {{ flex:0 0 auto; font-size:11.5px; font-weight:700; color:#7c8fb0; }}
  .pic {{ display:block; background:#e9eff8; border-top:1px solid var(--line); border-bottom:1px solid var(--line); }}
  .pic img {{ display:block; width:100%; height:auto; }}
  .cardbtns {{ display:flex; gap:8px; padding:10px 14px 12px; }}
  .cardbtns .btn {{ flex:1; }}
  .copybox {{ margin-top:22px; padding:16px 14px 12px; background:var(--card); border:1px solid var(--line); border-radius:18px; box-shadow:var(--shadow); }}
  .copybox h2 {{ margin:0; font-size:17px; font-weight:900; letter-spacing:-.02em; }}
  .copybox .sub {{ margin:4px 0 0; font-size:12.5px; color:var(--sub); }}
  .copybox .cardbtns {{ padding:12px 0 4px; flex-wrap:wrap; }}
  .copybox .cardbtns .btn {{ flex:1 1 150px; }}
  details {{ margin-top:8px; border-top:1px dashed var(--line); padding-top:10px; }}
  summary {{ cursor:pointer; font-size:13.5px; font-weight:800; color:#14315e; }}
  pre {{ margin:10px 0 0; padding:12px; background:#f5f8fd; border:1px solid var(--line); border-radius:12px; font-family:inherit; font-size:13px; line-height:1.65; white-space:pre-wrap; word-break:break-word; max-height:420px; overflow:auto; }}
  footer {{ margin-top:22px; padding:0 2px; font-size:12.5px; color:#7c8fb0; line-height:1.7; }}
  footer a {{ color:#2158e8; text-decoration:none; font-weight:700; }}
  #toast {{ position:fixed; left:50%; bottom:22px; transform:translate(-50%,20px); z-index:60; max-width:calc(100vw - 28px); padding:11px 16px; border-radius:999px; background:rgba(8,22,51,.94); color:#fff; font-size:13.5px; font-weight:700; opacity:0; pointer-events:none; transition:opacity .2s, transform .2s; text-align:center; }}
  #toast.on {{ opacity:1; transform:translate(-50%,0); }}
  @media (min-width:640px) {{
    .hero h1 {{ font-size:26px; }}
    .cardhead {{ padding:14px 18px 12px; }}
    .cardbtns {{ padding:12px 18px 14px; }}
  }}
</style>
</head>
<body>
  <div class="topbar">
    <div class="topbar-in">
      <a href="../">← 콩이 비서실</a>
      <a href="../naver.html">📝 네이버 복붙함</a>
      <span class="cbtitle">🖼️ 쇼다마 상세페이지 v3 · 17장</span>
    </div>
  </div>

  <div class="wrap">
    <header class="hero">
      <h1>🖼️ 쇼다마 2027 NEW · AI 자동화 1기 상세페이지 <span>v3.4.8 모바일 확장판 · 17장</span></h1>
      <p class="sub">2026년 12월 27일 (일) · v3.4.8 · <b>01번 히어로 개강 일정 제목 '2027년 1월 개강 일정'으로 정리(16번과 통일)</b> · 15번 헤드라인 교체(2027년 1월, 가격은 그대로 / 더 업그레이드된 커리큘럼과 / AI 시스템으로 시작합니다) + 01번 히어로 1줄 캡슐 리본 추가 · 07 수강생 C 여성 아바타 + 14 비추천 빨간 박스 삭제(추천 박스 단독 확장) · 01·09 주황 얼리버드 배너 1줄 정리 · 06 수강생 A 남성 아바타 · 07 수강생 C·D 실제 카페 후기 원문 짝 배치 · 06·07 매출 숫자·캡처 크게 강조 · 수강유형 3카드 한 줄 정렬 통일 · ↓20만 원 할인 강조 · 얼리버드 <b>12월 31일(목)</b> 마감 · 김포반(수) 1/13 잔여 1석 · 부산반(일) 1/10 마감 · 온라인 실시간 LIVE 반(목) 1/14 · 오프라인 장소 <b>김포 구래역 인근</b> 반영 · 860px 폭 PNG 17장 + 전체 미리보기</p>
      <div class="chips">
        <span class="chip">17장</span>
        <span class="chip">v3.4.8</span>
        <span class="chip">01 개강 일정 제목 정리</span>
        <span class="chip">15 헤드라인 교체</span>
        <span class="chip">01 히어로 1줄 리본</span>
        <span class="chip">주황 얼리버드 배너 1줄</span>
        <span class="chip">수강생 A 남성 아바타</span>
        <span class="chip">수강생 C 여성 아바타</span>
        <span class="chip">비추천 박스 삭제</span>
        <span class="chip">C·D 실제 카페 후기</span>
        <span class="chip">얼리버드 12/31(목)</span>
        <span class="chip">김포반(수) 1/13 잔여 1석</span>
        <span class="chip">부산반(일) 1/10 마감</span>
        <span class="chip">온라인 실시간 LIVE 반(목) 1/14</span>
        <span class="chip">김포 구래역 인근</span>
        <span class="chip">EARLY BIRD COUPON</span>
        <span class="chip">↓20만 원 할인 강조</span>
        <span class="chip">06·07 매출 숫자·캡처 크게 강조</span>
        <span class="chip">모바일 가독성 확대</span>
      </div>
      <div class="howto">
        <ol>
          <li>각 장을 <b>눌러서 원본 크기</b>로 볼 수 있어요.</li>
          <li><b>💾 이 이미지 저장</b>을 누르면 그 장만 폰에 바로 저장돼요.</li>
          <li>카페에 올릴 땐 위에서부터 <b>01 → 17 순서</b>로 올려 주세요.</li>
        </ol>
      </div>
      <div class="herobtns">
        <button class="btn btn-primary" type="button" id="batchAll">⬇️ 17장 전체 순서대로 저장</button>
        <a class="btn" href="{PREVIEW_URL}" download="{PREVIEW_NAME}" data-save-img>🖼️ 전체 미리보기 저장</a>
      </div>
      <p class="hint">전체 저장은 한 장씩 차례로 내려받아요. 브라우저가 ‘여러 파일 다운로드 허용’을 물으면 <b>허용</b>을 눌러 주세요.</p>
    </header>

    <div class="batchbar">
      <span class="st" id="batchStatus">17장 준비 완료 · 원하는 장만 눌러 저장해도 돼요</span>
    </div>
{''.join(cards)}

    <section class="copybox" id="copy">
      <h2>📋 카페 복붙용 텍스트 (17장 · 12월 27일 기준)</h2>
      <p class="sub">아래 버튼으로 제목(안)·본문을 복사해 카페 본문에 붙여넣고, 이미지 01~17을 순서대로 올려 주세요.</p>
      <div class="cardbtns">
        <button class="btn btn-primary" type="button" data-copy="title">📋 제목(안) 복사</button>
        <button class="btn btn-primary" type="button" data-copy="body">✨ 본문 복사</button>
        <a class="btn" href="{TEXT_URL}" target="_blank" rel="noopener">📄 텍스트 파일 열기</a>
      </div>
      <details>
        <summary>제목(안)·본문 미리보기 펼치기</summary>
        <pre id="previewText"></pre>
      </details>
    </section>

    <footer>
      쇼다마 2027 NEW · AI 자동화 1기 상세페이지 v3.4.8 모바일 확장판 · 원본 폴더 <b>downloads/shodama-detail-2027-ai-v3/</b> ·
      <a href="../">콩이 비서실</a> · <a href="../naver.html">📝 네이버 복붙함</a><br>
      ※ 카페 <b>cafe.naver.com/emshow/116</b> 글은 아직 수정·게시하지 않은 검수용 초안입니다.
    </footer>
  </div>

  <div id="toast" role="status" aria-live="polite"></div>

  <script id="detail-data" type="application/json">{data_json}</script>
  <script>
  (function () {{
    "use strict";
    var DATA = JSON.parse(document.getElementById('detail-data').textContent);
    document.getElementById('previewText').textContent = DATA.title + '\\n\\n' + DATA.body;

    var toastTimer;
    function toast(msg) {{
      var t = document.getElementById('toast');
      t.textContent = msg;
      t.classList.add('on');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(function () {{ t.classList.remove('on'); }}, 2200);
    }}
    function sleep(ms) {{ return new Promise(function (r) {{ setTimeout(r, ms); }}); }}

    function triggerDownload(url, name, revoke) {{
      var a = document.createElement('a');
      a.href = url; a.download = name; a.rel = 'noopener'; a.style.display = 'none';
      document.body.appendChild(a); a.click(); document.body.removeChild(a);
      if (revoke) setTimeout(function () {{ URL.revokeObjectURL(url); }}, 4000);
    }}

    function saveOne(link) {{
      var url = link.getAttribute('href');
      var name = link.getAttribute('download') || 'image.png';
      if (!window.fetch || !window.URL || !URL.createObjectURL) {{
        triggerDownload(url, name, false);
        return Promise.resolve(true);
      }}
      return fetch(url).then(function (res) {{
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.blob();
      }}).then(function (blob) {{
        triggerDownload(URL.createObjectURL(blob), name, true);
        return true;
      }}).catch(function () {{
        try {{ triggerDownload(url, name, false); return true; }} catch (e) {{ return false; }}
      }});
    }}

    function flash(btn, label) {{
      if (!btn.getAttribute('data-label')) btn.setAttribute('data-label', btn.textContent);
      btn.classList.add('done');
      btn.textContent = label || '✅ 저장 완료!';
      clearTimeout(btn._t);
      btn._t = setTimeout(function () {{
        btn.classList.remove('done');
        btn.textContent = btn.getAttribute('data-label');
      }}, 1800);
    }}

    // 개별 저장 버튼 (fetch → Blob → download, 실패 시 기본 다운로드)
    document.addEventListener('click', function (e) {{
      var link = e.target.closest('a[data-save-img]');
      if (link) {{
        e.preventDefault();
        saveOne(link).then(function (ok) {{
          if (ok) {{
            flash(link, '✅ 저장 완료!');
            toast('💾 저장 완료 — 다운로드 폴더의 ' + (link.getAttribute('download') || '이미지') + ' 파일을 확인하세요');
          }} else {{
            toast('저장이 막혔어요. 🔍 원본 보기를 눌러 길게 눌러 저장해 주세요');
          }}
        }});
        return;
      }}

      var copyBtn = e.target.closest('button[data-copy]');
      if (copyBtn) {{
        var kind = copyBtn.getAttribute('data-copy');
        var text = kind === 'title' ? DATA.title : DATA.body;
        function okCopy() {{
          flash(copyBtn, '✅ 복사 완료!');
          toast(kind === 'title' ? '📋 제목 복사 완료 — 카페 제목 칸에 붙여넣으세요' : '✨ 본문 복사 완료 — 카페 본문에 붙여넣으세요');
        }}
        function legacyCopy() {{
          var ta = document.createElement('textarea');
          ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.top = '-1000px';
          document.body.appendChild(ta); ta.select();
          var done = false;
          try {{ done = document.execCommand('copy'); }} catch (err) {{ done = false; }}
          document.body.removeChild(ta);
          if (done) okCopy(); else toast('복사가 막혔어요. 미리보기를 펼쳐 직접 선택해 복사해 주세요');
        }}
        if (navigator.clipboard && navigator.clipboard.writeText && window.isSecureContext) {{
          navigator.clipboard.writeText(text).then(okCopy, legacyCopy);
        }} else {{
          legacyCopy();
        }}
      }}
    }});

    // 17장 전체 순서대로 저장
    var batchBtn = document.getElementById('batchAll');
    var statusEl = document.getElementById('batchStatus');
    batchBtn.addEventListener('click', function () {{
      if (batchBtn.disabled) return;
      var links = Array.prototype.slice.call(document.querySelectorAll('a[data-save-img][data-order]'));
      links.sort(function (a, b) {{ return (+a.getAttribute('data-order')) - (+b.getAttribute('data-order')); }});
      batchBtn.disabled = true;
      var i = 0, okCount = 0;
      function next() {{
        if (i >= links.length) {{
          batchBtn.disabled = false;
          batchBtn.textContent = '⬇️ 17장 전체 순서대로 저장';
          statusEl.textContent = '✅ ' + okCount + ' / ' + links.length + '장 저장 요청 완료 — 다운로드 폴더를 확인하세요';
          toast('✅ ' + okCount + '장 저장 완료 — 다운로드 폴더의 01~17번 파일을 확인하세요');
          return;
        }}
        var link = links[i];
        var name = link.getAttribute('download') || '';
        statusEl.textContent = '⏳ 저장 중 ' + (i + 1) + ' / ' + links.length + ' — ' + name;
        saveOne(link).then(function (ok) {{
          if (ok) okCount++;
          i++;
          setTimeout(next, 700);
        }});
      }}
      next();
    }});
  }})();
  </script>
</body>
</html>
"""

out = PV / "shodama-detail-v3.html"
out.write_text(page, encoding="utf-8")
print("wrote", out, len(page), "chars;", len(PAGES), "pages; title:", title[:40])
