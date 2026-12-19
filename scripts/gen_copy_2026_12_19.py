#!/usr/bin/env python3
"""2026-12-19 네이버 카페 원클릭 복붙 페이지(pv/copy-2026-12-19.html) 생성.

원문(복사용 txt)의 문단·빈 줄 구조는 그대로 두고,
원본 서식 md의 [소제목]/[강조]/[핵심] 표시를 문단별 서식으로 옮긴다.
  H -> <span style="font-size:24px;color:#0078cb;"><b>…</b></span>
  P -> <span style="color:#0078cb;"><b>…</b></span>   ('· ' 앞머리는 스팬 밖)
  R -> <span style="color:#e53935;"><b>…</b></span>
  B -> 일반 문단
문단 사이(그리고 마지막 문단 뒤)에는 <p><br></p> 빈 줄 1줄.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]            # /workspace
REPO = Path(__file__).resolve().parents[1]            # dashboards/kong-office
OUT = REPO / "pv" / "copy-2026-12-19.html"

SHODAMA_MD = ROOT / "memory/clones/1894b4c8-4hokongi3/pickle/2026-12-16-1442/received/0-2026-12-16-shodama-ai-seller-6posts.md"
SHODAMA_TXT = ROOT / "downloads/shodama-ai-2026-12-19-am-복사용.txt"
PICKLE_MD = ROOT / "memory/clones/1894b4c8-4hokongi3/pickle/2026-12-16-1314/received/0-2026-12-16-picklemuse-naver-cafe-1217-18-10posts.md"
PICKLE_TXT = ROOT / "downloads/picklemuse-2026-12-19-복사용.txt"


def md_section_body(md_path: Path, heading_prefix: str, next_prefix: str) -> list[str]:
    lines = md_path.read_text(encoding="utf-8").split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith(heading_prefix))
    end = next(i for i, l in enumerate(lines) if l.startswith(next_prefix) and i > start)
    sec = lines[start:end]
    b = next(i for i, l in enumerate(sec) if l.strip() == "### 본문")
    body = sec[b + 1:]
    while body and body[-1].strip() in ("", "---"):
        body.pop()
    return body


def parse_md_items(body_lines: list[str]) -> list[tuple[str, str]]:
    """md 본문을 (서식, 줄텍스트) 목록으로."""
    items: list[tuple[str, str]] = []
    for l in body_lines:
        if not l.strip():
            continue
        s = l
        style = "B"
        m = re.match(r"^\[(소제목|강조|핵심): [^\]]+\]\s?(.*)$", s)
        if m:
            style = {"소제목": "H", "강조": "P", "핵심": "R"}[m.group(1)]
            s = m.group(2)
        else:
            mm = re.match(r"^(· )\[(강조|핵심): [^\]]+\]\s?(.*)$", s)
            if mm:
                style = {"강조": "P", "핵심": "R"}[mm.group(2)]
                s = mm.group(1) + mm.group(3)
            else:
                assert not re.search(r"\[(소제목|강조|핵심):", s), f"unparsed style tag: {s[:80]}"
        items.append((style, s))
    return items


def parse_txt_paras(body_text: str) -> list[list[str]]:
    paras: list[list[str]] = []
    cur: list[str] = []
    for l in body_text.split("\n"):
        if l.strip() == "":
            if cur:
                paras.append(cur)
                cur = []
        else:
            cur.append(l.rstrip())
    if cur:
        paras.append(cur)
    return paras


def build_blocks(md_body: list[str], txt_body: str) -> list[dict]:
    items = parse_md_items(md_body)
    paras = parse_txt_paras(txt_body)
    blocks: list[dict] = []
    i = 0
    for p in paras:
        k = len(p)
        sub = items[i:i + k]
        assert [x[1] for x in sub] == p, (
            "txt 문단이 원본 서식 md와 어긋남: " + repr(p[:2]) + " != " + repr([x[1][:60] for x in sub])
        )
        styles = {x[0] for x in sub}
        assert len(styles) == 1, f"문단 안 서식이 섞임: {styles}"
        assert sub[0][0] != "P" or len(p) == 1, "강조 문단은 한 줄이어야 함"
        blocks.append({"t": sub[0][0], "lines": p})
        i += k
    assert i == len(items), f"md 항목이 남음: {items[i:]}"
    return blocks


def inline_html(style: str, text: str) -> str:
    e = html.escape(text, quote=False)
    if style == "H":
        return f'<span style="font-size:24px;color:#0078cb;"><b>{e}</b></span>'
    if style == "P":
        if text.startswith("· "):
            return f'· <span style="color:#0078cb;"><b>{html.escape(text[2:], quote=False)}</b></span>'
        return f'<span style="color:#0078cb;"><b>{e}</b></span>'
    if style == "R":
        return f'<span style="color:#e53935;"><b>{e}</b></span>'
    return e


def blocks_html(blocks: list[dict]) -> str:
    out: list[str] = []
    for b in blocks:
        inner = "<br>".join(inline_html(b["t"], line) for line in b["lines"])
        out.append(f"<p>{inner}</p>")
        out.append("<p><br></p>")
    return "\n".join(out)


def blocks_plain(blocks: list[dict]) -> str:
    return "\n\n".join("\n".join(b["lines"]) for b in blocks)


def parse_txt(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    head, _, rest = raw.partition("제목:\n")
    board_line = head.strip().splitlines()[0]
    assert board_line.startswith("게시판:"), board_line
    board = board_line.split(":", 1)[1].strip()
    title, _, rest = rest.partition("\n\n본문:\n")
    title = title.strip()
    body, _, rest = rest.partition("\n태그:\n")
    tags = rest.strip()
    return {"board_line": board, "title": title, "body": body.strip("\n"), "tags": tags}


def main() -> int:
    shodama_txt = parse_txt(SHODAMA_TXT)
    pickle_txt = parse_txt(PICKLE_TXT)

    shodama_blocks = build_blocks(
        md_section_body(SHODAMA_MD, "## 2. ", "## 3. "), shodama_txt["body"]
    )
    pickle_blocks = build_blocks(
        md_section_body(PICKLE_MD, "## 6. ", "## 7. "), pickle_txt["body"]
    )

    articles = [
        {
            "id": "shodama",
            "n": "1",
            "cafe": "쇼다마 카페",
            "cafeHost": "cafe.naver.com/emshow",
            "cafeUrl": "https://cafe.naver.com/emshow",
            "board": "AI 에이전트 활용 꿀팁🚀",
            "visibility": "전체 공개",
            "title": shodama_txt["title"],
            "tags": shodama_txt["tags"],
            "blocks": shodama_blocks,
            "html": blocks_html(shodama_blocks),
            "plain": blocks_plain(shodama_blocks),
        },
        {
            "id": "picklemuse",
            "n": "2",
            "cafe": "피클 · 뮤즈 카페",
            "cafeHost": "cafe.naver.com/picklemuse",
            "cafeUrl": "https://cafe.naver.com/picklemuse",
            "board": "AI 비서 실전 꿀팁 & 프롬프트📚",
            "visibility": "",
            "title": pickle_txt["title"],
            "tags": pickle_txt["tags"],
            "blocks": pickle_blocks,
            "html": blocks_html(pickle_blocks),
            "plain": blocks_plain(pickle_blocks),
        },
    ]

    # 검증: 원문 txt 본문과 plain 텍스트 일치
    for art, txt in zip(articles, (shodama_txt, pickle_txt)):
        norm = lambda s: re.sub(r"\n{2,}", "\n\n", s.strip())
        assert norm(art["plain"]) == norm(txt["body"]), f"{art['id']} plain != txt"
        assert "[소제목" not in art["html"] and "[강조" not in art["html"] and "[핵심" not in art["html"]
        assert "&lt;" not in art["plain"]

    data_json = json.dumps({"date": "2026-12-19", "articles": articles}, ensure_ascii=False)
    data_json = data_json.replace("</", "<\\/")

    cards = []
    for art in articles:
        vis = f' · <span class="vis">{html.escape(art["visibility"])}</span>' if art["visibility"] else ""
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
      <button class="btn btn-copy" type="button" data-copy="tags" data-art="{art["id"]}">🏷️ 태그 복사</button>
    </div>
    <p class="hint">본문 버튼을 누르면 <strong>소제목 24px 굵게 파랑(#0078cb)</strong> · <strong style="color:#0078cb">강조 파랑 굵게</strong> · <strong style="color:#e53935">주의 빨강(#e53935) 굵게</strong> · 문단 사이 빈 줄 1줄이 그대로 담겨요. 카페 본문 칸에 <kbd>Ctrl</kbd>+<kbd>V</kbd> 하세요.</p>

    <div class="tags-row">
      <span class="tags-label">태그</span>
      <span class="tags-text">{html.escape(art["tags"])}</span>
    </div>

    <details class="preview">
      <summary>👁 본문 미리보기 (서식 그대로 보기)</summary>
      <div class="pv-body">{art["html"]}</div>
    </details>

    <div class="rich-src" id="richsrc-{art["id"]}" aria-hidden="true">{art["html"]}</div>
  </section>''')

    page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#16233a">
<meta name="robots" content="noindex">
<meta name="description" content="2026년 12월 19일(토) 네이버 카페 쇼다마·피클뮤즈 글 2편을 PC에서 제목·본문 서식째·태그 원클릭으로 복사해 붙여넣는 페이지">
<title>📋 네이버 카페 원클릭 복붙 · 12월 19일 (토) · 콩이 비서실</title>
<style>
  :root {{
    --bg: #f6f7f9;
    --card: #ffffff;
    --card-muted: #f0f2f5;
    --text: #111827;
    --text-sub: #6b7280;
    --border: #e5e7eb;
    --accent: #2563eb;
    --accent-soft: #eff6ff;
    --cafe: #b45309;
    --cafe-soft: #fffbeb;
    --cafe-line: #fde68a;
    --ok: #059669;
    --ok-soft: #ecfdf5;
    --shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--text);
    font-family: "Pretendard", "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", -apple-system, BlinkMacSystemFont, system-ui, sans-serif;
    font-size: 15px;
    line-height: 1.65;
    -webkit-font-smoothing: antialiased;
  }}
  a {{ color: inherit; }}
  .topbar {{
    position: sticky; top: 0; z-index: 30;
    background: #16233a;
    color: #fdf8ee;
    border-bottom: 1px solid rgba(217, 169, 74, .34);
  }}
  .topbar-in {{
    max-width: 880px; margin: 0 auto; padding: 0 16px;
    display: flex; align-items: center; gap: 10px; height: 50px;
  }}
  .topbar-in a {{
    color: #cbd5e1; text-decoration: none; font-size: 12.5px; font-weight: 600;
    white-space: nowrap;
  }}
  .topbar-in a:hover {{ color: #fff; }}
  .topbar-in .cbtitle {{
    margin-left: auto; font-size: 13px; font-weight: 700; color: #fdf8ee; white-space: nowrap;
    overflow: hidden; text-overflow: ellipsis;
  }}
  .wrap {{ max-width: 880px; margin: 0 auto; padding: 0 16px 56px; }}
  .hero {{ padding: 18px 2px 4px; }}
  .hero h1 {{
    margin: 0; font-size: 21px; font-weight: 800; letter-spacing: -0.02em; line-height: 1.35;
  }}
  .hero .sub {{ margin: 5px 0 0; font-size: 13px; color: var(--text-sub); }}
  .howto {{
    margin: 12px 0 0; padding: 12px 14px;
    background: var(--card); border: 1px solid var(--border); border-radius: 12px;
    font-size: 13px; color: #374151; line-height: 1.75;
  }}
  .howto b {{ color: var(--accent); }}
  .howto ol {{ margin: 0; padding-left: 19px; }}
  .howto li {{ margin: 1px 0; }}

  .art {{
    margin-top: 14px; padding: 18px 18px 14px;
    background: var(--card); border: 1px solid var(--border); border-radius: 16px;
    box-shadow: var(--shadow);
  }}
  .art-head {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .art-head .num {{
    width: 22px; height: 22px; border-radius: 999px;
    background: var(--cafe); color: #fff; font-size: 12px; font-weight: 800;
    display: inline-grid; place-items: center; flex: 0 0 auto;
  }}
  .art-head .cafe {{ font-size: 15.5px; font-weight: 800; color: var(--cafe); letter-spacing: -0.01em; }}
  .art-head .host {{
    font-size: 12px; color: var(--text-sub); background: var(--card-muted);
    padding: 1px 8px; border-radius: 999px;
  }}
  .board-row {{
    display: flex; align-items: center; gap: 8px; flex-wrap: wrap;
    margin-top: 11px; padding: 9px 12px;
    background: var(--cafe-soft); border: 1px solid var(--cafe-line); border-radius: 11px;
  }}
  .board-label {{
    font-size: 11px; font-weight: 800; color: #92400e; background: #fde68a;
    border-radius: 6px; padding: 1px 7px; white-space: nowrap;
  }}
  .board-name {{ font-size: 14px; font-weight: 800; color: #78350f; word-break: keep-all; }}
  .board-row .vis {{ font-size: 12px; font-weight: 700; color: #92400e; }}

  .title-row {{
    display: flex; align-items: center; gap: 10px; flex-wrap: wrap;
    margin-top: 12px;
  }}
  .title-text {{
    flex: 1 1 420px; margin: 0; padding: 10px 12px;
    font-size: 16.5px; font-weight: 700; line-height: 1.45; letter-spacing: -0.01em;
    word-break: keep-all; background: #f9fafb; border: 1px dashed var(--border); border-radius: 10px;
    user-select: text;
  }}

  .actions {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin-top: 12px; }}
  .btn {{
    display: inline-flex; align-items: center; justify-content: center; gap: 5px;
    padding: 9px 14px; border-radius: 10px;
    border: 1px solid var(--border); background: var(--card); color: var(--text);
    font: inherit; font-size: 13.5px; font-weight: 700; text-decoration: none;
    cursor: pointer; white-space: nowrap;
    transition: background .15s ease, border-color .15s ease, color .15s ease, transform .05s ease;
  }}
  .btn:hover {{ border-color: var(--accent); color: var(--accent); }}
  .btn:active {{ transform: translateY(1px); }}
  .btn-primary {{ background: var(--accent); border-color: var(--accent); color: #fff; }}
  .btn-primary:hover {{ color: #fff; filter: brightness(1.06); }}
  .btn-big {{ padding: 13px 20px; font-size: 15px; border-radius: 12px; box-shadow: 0 6px 16px -10px rgba(37, 99, 235, .8); }}
  .btn.done, .btn-primary.done {{
    background: var(--ok-soft); border-color: var(--ok); color: var(--ok); box-shadow: none;
  }}
  .btn-primary.done {{ background: var(--ok); color: #fff; }}

  .hint {{ margin: 9px 0 0; font-size: 12px; color: var(--text-sub); line-height: 1.65; }}
  .hint strong {{ font-weight: 800; }}
  kbd {{
    display: inline-block; padding: 1px 5px; border: 1px solid #d1d5db; border-bottom-width: 2px;
    border-radius: 5px; background: #f9fafb; font-family: inherit; font-size: 11px; font-weight: 700; color: #374151;
  }}

  .tags-row {{ display: flex; gap: 8px; margin-top: 10px; font-size: 12.5px; color: #4b5563; line-height: 1.6; }}
  .tags-label {{
    flex: 0 0 auto; align-self: flex-start; font-size: 11px; font-weight: 800; color: #4b5563;
    background: var(--card-muted); border-radius: 6px; padding: 1px 7px; margin-top: 1px;
  }}
  .tags-text {{ user-select: text; word-break: keep-all; }}

  details.preview {{ margin-top: 12px; border-top: 1px solid var(--border); }}
  details.preview summary {{
    cursor: pointer; padding: 11px 2px 9px; font-size: 13px; font-weight: 700; color: #374151;
    list-style: none;
  }}
  details.preview summary::-webkit-details-marker {{ display: none; }}
  details.preview summary::before {{ content: "▸ "; color: var(--text-sub); }}
  details.preview[open] summary::before {{ content: "▾ "; }}
  .pv-body {{
    max-width: 700px; margin: 0 0 8px; padding: 20px 22px;
    border: 1px solid var(--border); border-radius: 12px; background: #fff;
    font-size: 15px; line-height: 1.7; color: #141414;
    overflow-wrap: anywhere;
  }}
  .pv-body p {{ margin: 0; }}

  .rich-src {{
    position: absolute;
    left: -9999px;
    top: 0;
    width: 720px;
  }}

  footer {{
    margin-top: 24px; padding-top: 14px; border-top: 1px solid var(--border);
    font-size: 12px; color: var(--text-sub); text-align: center; line-height: 1.8;
  }}
  footer a {{ color: var(--accent); text-decoration: none; font-weight: 700; }}

  #toast {{
    position: fixed; left: 50%; bottom: 26px;
    transform: translate(-50%, 14px);
    background: #1f2937; color: #f9fafb;
    font-size: 13px; font-weight: 700;
    padding: 10px 17px; border-radius: 999px;
    opacity: 0; pointer-events: none;
    transition: opacity .2s ease, transform .2s ease;
    z-index: 60; box-shadow: 0 8px 24px -8px rgba(0, 0, 0, .45);
    max-width: 90vw; text-align: center;
  }}
  #toast.on {{ opacity: 1; transform: translate(-50%, 0); }}

  @media print {{
    .topbar, .btn, #toast {{ display: none !important; }}
  }}
</style>
</head>
<body>
  <div class="topbar">
    <div class="topbar-in">
      <a href="../">← 콩이 비서실</a>
      <span class="cbtitle">📋 네이버 카페 원클릭 복붙 · 2026년 12월 19일 (토)</span>
    </div>
  </div>

  <div class="wrap">
    <div class="hero">
      <h1>📋 네이버 카페 원클릭 복붙 <span style="font-size:14px;font-weight:700;color:#6b7280">2026년 12월 19일 (토) · PC용</span></h1>
      <p class="sub">오늘 올릴 네이버 카페 글 2편이에요. 버튼 한 번으로 제목·본문(서식 그대로)·태그를 복사해 붙여넣으세요.</p>
      <div class="howto">
        <ol>
          <li><b>카페 글쓰기</b>를 열고 위에서 <b>게시판</b>을 고릅니다.</li>
          <li><b>📋 제목 복사</b> → 제목 칸에 <kbd>Ctrl</kbd>+<kbd>V</kbd></li>
          <li><b>✨ 본문 서식째 복사</b> → 본문 칸에 <kbd>Ctrl</kbd>+<kbd>V</kbd> (파랑 소제목·강조, 빨강 주의, 빈 줄까지 그대로)</li>
          <li><b>🏷️ 태그 복사</b> → 태그 칸이 있으면 <kbd>Ctrl</kbd>+<kbd>V</kbd> (태그 입력 칸이 없으면 넘어가셔도 돼요)</li>
        </ol>
      </div>
    </div>
{"".join(cards)}

    <footer>
      2026-12-19 (토) 네이버 카페 글 2편 전용 페이지 · <a href="../">콩이 비서실</a> · <a href="../naver.html">📝 네이버 복붙함</a>
    </footer>
  </div>

  <div id="toast" role="status" aria-live="polite"></div>

  <script id="copy-data" type="application/json">{data_json}</script>
  <script>
  (function () {{
    "use strict";
    var DATA = JSON.parse(document.getElementById('copy-data').textContent);
    var ART = {{}};
    DATA.articles.forEach(function (a) {{ ART[a.id] = a; }});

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

    function flash(btn) {{
      if (!btn.getAttribute('data-label')) btn.setAttribute('data-label', btn.textContent);
      btn.classList.add('done');
      btn.textContent = '✅ 복사 완료!';
      clearTimeout(btn._t);
      btn._t = setTimeout(function () {{
        btn.classList.remove('done');
        btn.textContent = btn.getAttribute('data-label');
      }}, 2000);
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
      var btn = e.target.closest('button[data-copy]');
      if (!btn) return;
      var a = ART[btn.getAttribute('data-art')];
      if (!a) return;
      var kind = btn.getAttribute('data-copy');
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

    OUT.write_text(page, encoding="utf-8")

    # ── 검증 출력 ──
    for art in articles:
        h = art["html"]
        print(f"[{art['id']}] blocks={len(art['blocks'])} "
              f"H={h.count('font-size:24px;color:#0078cb;')} "
              f"P={h.count('color:#0078cb;') - h.count('font-size:24px;color:#0078cb;')} "
              f"R={h.count('color:#e53935;')}")
        print(f"   title={art['title']}")
        print(f"   tags={art['tags']}")
        print(f"   paragraphs(p)={h.count('<p>')} blanks={h.count('<p><br></p>')}")
    print("wrote", OUT, OUT.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
