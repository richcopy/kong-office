#!/usr/bin/env python3
"""콩이 비서실 데이터 갱신기.

매일 22:00 노션 업무 현황판 갱신 뒤에 이 스크립트로 data.json 을 고치고 푸시하면
GitHub Pages(https://richcopy.github.io/kong-office/)가 1분 안에 새로 반영된다.

사용 예 -------------------------------------------------------------
  # 1) 오늘 발행 링크·수치만 바꾸기 (dotted path, 값은 JSON 으로 해석)
  python3 scripts/update_data.py \
      --set schedule.0.url=https://blog.naver.com/ematshow/224499000000 \
      --set revenue.youtube.d28=45.10 \
      --set stats.published_ematshow=7 \
      --push

  # 2) 패치 파일로 한 번에 (data.json 과 같은 구조의 일부만 담아도 됨)
  python3 scripts/update_data.py --patch /tmp/kong-patch.json --push

  # 3) 새 날짜로 루틴 상태 초기화(어제 링크를 지우고 전부 '예정'으로)
  python3 scripts/update_data.py --new-day 2026-12-01 --push

  # 4) 확인만 (파일 안 씀)
  python3 scripts/update_data.py --set stats.published_ematshow=8 --dry-run

규칙 -----------------------------------------------------------------
* meta.updated_at / meta.updated_label / meta.version 은 자동으로 채운다.
* --new-day 는 today 를 새 날짜로 바꾸고, schedule · ggultem.slots 의 status 를
  'planned', url/insta/threads 를 빈 값으로 되돌린다(요일별 편성은 그대로).
* 푸시는 --push 를 줬을 때만 한다(기본은 파일만 수정).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
WEEKDAY_KO = ["월", "화", "수", "목", "금", "토", "일"]
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data.json")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, path)


def deep_merge(base, patch):
    """patch 의 값으로 base 를 덮어쓴다. dict 는 재귀, list 는 통째 교체."""
    if isinstance(base, dict) and isinstance(patch, dict):
        for k, v in patch.items():
            if k in base and isinstance(base[k], dict) and isinstance(v, dict):
                deep_merge(base[k], v)
            else:
                base[k] = v
        return base
    return patch


def parse_value(raw):
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return raw


def set_path(data, dotted, value):
    parts = dotted.split(".")
    cur = data
    for i, key in enumerate(parts[:-1]):
        if isinstance(cur, list):
            idx = int(key)
            cur = cur[idx]
        else:
            nxt = parts[i + 1]
            if key not in cur or not isinstance(cur[key], (dict, list)):
                cur[key] = [] if _is_index(nxt) else {}
            cur = cur[key]
    last = parts[-1]
    if isinstance(cur, list):
        cur[int(last)] = value
    else:
        cur[last] = value


def _is_index(s):
    try:
        int(s)
        return True
    except ValueError:
        return False


def stamp(data, now):
    meta = data.setdefault("meta", {})
    meta["updated_at"] = now.isoformat(timespec="seconds")
    meta["updated_label"] = f"{now.month}월 {now.day}일 ({WEEKDAY_KO[now.weekday()]}) {now:%H:%M}"
    meta["version"] = int(meta.get("version", 0)) + 1


def new_day(data, day_str):
    d = datetime.strptime(day_str, "%Y-%m-%d").date()
    data["today"] = {
        "date": day_str,
        "label": f"{d.month}월 {d.day}일 ({WEEKDAY_KO[d.weekday()]})",
        "weekday": WEEKDAY_KO[d.weekday()],
    }
    for item in data.get("schedule", []):
        item["status"] = "planned"
        item["url"] = ""
        item.pop("extra_url", None)
    for slot in (data.get("ggultem") or {}).get("slots", []):
        slot["status"] = "planned"
        for key in ("insta", "threads", "item", "price"):
            if key in slot:
                slot[key] = ""
    stats = data.setdefault("stats", {})
    stats["published_ematshow"] = 0
    stats["published_ggultem"] = 0


def git_push(message):
    cmds = [
        ["git", "add", "-A"],
        ["git", "commit", "-m", message],
        ["git", "push", "origin", "HEAD:main"],
    ]
    for cmd in cmds:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        out = (r.stdout + r.stderr).strip()
        print("$ " + " ".join(cmd))
        if out:
            print("  " + out.replace("\n", "\n  "))
        # 커밋할 게 없으면 commit 이 1로 끝난다 — 그건 실패가 아니다.
        if r.returncode != 0 and cmd[1] != "commit":
            return False
        if r.returncode != 0 and "nothing to commit" not in out:
            return False
    return True


def main():
    ap = argparse.ArgumentParser(description="콩이 비서실 data.json 갱신")
    ap.add_argument("--patch", help="병합할 JSON 파일 경로")
    ap.add_argument("--set", dest="sets", action="append", default=[],
                    help="dotted.path=value (여러 번 사용 가능)")
    ap.add_argument("--new-day", help="YYYY-MM-DD — today 갱신 + 루틴 상태 초기화")
    ap.add_argument("--data", default=DATA, help="data.json 경로")
    ap.add_argument("--push", action="store_true", help="git commit + push")
    ap.add_argument("--dry-run", action="store_true", help="파일을 쓰지 않고 결과만 출력")
    ap.add_argument("--message", help="커밋 메시지")
    args = ap.parse_args()

    data = load(args.data)

    if args.patch:
        patch = load(args.patch)
        data = deep_merge(data, patch)

    for pair in args.sets:
        if "=" not in pair:
            sys.exit(f"--set 형식이 잘못됐어요: {pair}")
        key, raw = pair.split("=", 1)
        set_path(data, key.strip(), parse_value(raw.strip()))

    if args.new_day:
        new_day(data, args.new_day)

    now = datetime.now(KST)
    stamp(data, now)

    label = (data.get("meta") or {}).get("updated_label", "")
    if args.dry_run:
        print(json.dumps(data, ensure_ascii=False, indent=2)[:2000])
        print(f"\n[dry-run] {label} · 저장 안 함")
        return

    save(args.data, data)
    print(f"data.json 갱신 완료 · {label}")

    if args.push:
        msg = args.message or f"data: {label} 자동 갱신"
        ok = git_push(msg)
        print("푸시 완료" if ok else "푸시 실패 — 위 로그를 확인하세요")
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
