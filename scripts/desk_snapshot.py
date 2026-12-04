#!/usr/bin/env python3
"""콩이 데스크 스냅샷(desk.json) 갱신기.

`desk.html` 은 두 가지 길로 Tasks 탭을 읽는다.
  1) 실시간 — 근이님이 ⚙️ 연결 설정에서 Apps Script 웹앱 URL 을 넣은 경우(항상 최신)
  2) 스냅샷 — 아래 desk.json. 설정 전·다른 기기에서도 마지막 답장이 보이게 하는 사본.

이 스크립트는 2)를 만든다. `💻 피클 데스크 구글 시트 자동 처리` 실행이 일을 처리한
뒤에 부르면, 시트에 적힌 답장이 비서실 데스크 화면에도 (최대 5분 안에) 보인다.

  # 시트 → desk.json (파일만)
  python3 scripts/desk_snapshot.py

  # 갱신하고 GitHub Pages 에 반영
  python3 scripts/desk_snapshot.py --push

규칙 -------------------------------------------------------------------
* 읽는 곳: 구글 시트 `19i3nfY_iojx02qK2ui_KhwwqfEZxexPLy6bn0w2Nc-w` 의 `Tasks` 탭 (gog)
* 싣는 칸: Task · Status · Category · Reply · CreatedAt · UpdatedAt
  → `Result`(자세한 결과)와 `Id` 는 공개 페이지(desk.json)에 남기지 않는다.
* 최근 40줄, 최신이 위. 바뀐 게 없으면 파일을 건드리지 않는다.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

SHEET_ID = "19i3nfY_iojx02qK2ui_KhwwqfEZxexPLy6bn0w2Nc-w"
RANGE = "Tasks!A1:H400"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "desk.json"
MAX_ROWS = 40
KEEP = ("task", "status", "category", "reply", "createdAt", "updatedAt")
KST = timezone(timedelta(hours=9))


def read_sheet() -> list[list[str]]:
    proc = subprocess.run(
        ["gog", "--readonly", "sheets", "get", SHEET_ID, RANGE],
        capture_output=True, text=True, timeout=90,
    )
    if not proc.stdout.strip():
        raise RuntimeError(f"gog empty stdout (rc={proc.returncode}): {proc.stderr.strip()[:400]}")
    env = json.loads(proc.stdout)
    if not env.get("ok"):
        raise RuntimeError(f"gog failed: {json.dumps(env, ensure_ascii=False)[:400]}")
    return (env.get("data") or {}).get("values") or []


def build(values: list[list[str]]) -> dict:
    if not values:
        return []
    head = [str(h).strip() for h in values[0]]
    idx = {h: i for i, h in enumerate(head)}

    def col(row, name):
        i = idx.get(name)
        return str(row[i]).strip() if i is not None and i < len(row) else ""

    rows = []
    for row in values[1:]:
        task = col(row, "Task")
        if not task:
            continue
        rows.append({
            "task": task,
            "status": col(row, "Status").lower(),
            "category": col(row, "Category"),
            "reply": col(row, "Reply"),
            "createdAt": col(row, "CreatedAt"),
            "updatedAt": col(row, "UpdatedAt"),
        })
    rows.reverse()
    return rows[-MAX_ROWS:][::-1] if len(rows) > MAX_ROWS else rows


def git_push(message: str) -> bool:
    for cmd in (["git", "add", "desk.json"],
                ["git", "commit", "-m", message],
                ["git", "push", "origin", "HEAD:main"]):
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        out = (r.stdout + r.stderr).strip()
        print("$ " + " ".join(cmd))
        if out:
            print("  " + out.replace("\n", "\n  "))
        if r.returncode != 0 and cmd[1] != "commit":
            return False
        if r.returncode != 0 and "nothing to commit" not in out:
            return False
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description="콩이 데스크 desk.json 갱신")
    ap.add_argument("--push", action="store_true", help="git commit + push")
    ap.add_argument("--dry-run", action="store_true", help="파일을 쓰지 않고 결과만 출력")
    args = ap.parse_args()

    values = read_sheet()
    tasks = build(values)
    now = datetime.now(KST).strftime("%Y-%m-%d %H:%M:%S")
    payload = {
        "ok": True,
        "mode": "snapshot",
        "synced_at": now,
        "source": "Tasks!A:H",
        "tasks": tasks,
    }

    old = None
    if OUT.exists():
        try:
            old = json.loads(OUT.read_text(encoding="utf-8"))
        except Exception:
            old = None

    changed = True
    if old is not None and old.get("tasks") == tasks:
        changed = False
        # 시각만 갱신(내용이 같으면 커밋하지 않는다)
        payload["synced_at"] = old.get("synced_at") or now

    text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    if args.dry_run:
        print(text)
        return 0

    if not changed:
        print(f"변경 없음 — desk.json 그대로 ({len(tasks)}건)")
        return 0

    OUT.write_text(text, encoding="utf-8")
    print(f"desk.json 갱신 — {len(tasks)}건 · {payload['synced_at']}")
    if args.push:
        ok = git_push(f"💻 콩이 데스크: 시트 스냅샷 {payload['synced_at'][:16]} ({len(tasks)}건)")
        if not ok:
            print("푸시 실패", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
