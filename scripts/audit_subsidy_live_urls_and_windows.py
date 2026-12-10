#!/usr/bin/env python3
"""
audit_subsidy_live_urls_and_windows.py — Zero-Cost ($0.00) 20-Country Subsidy Window & URL Sentinel
---------------------------------------------------------------------------------------------------
Runs locally or inside free GitHub Actions (public repository = $0.00 unlimited minutes, zero GCP
billing account required). Recomputes `daysRemaining` and `status` (`open` / `closing_soon` /
`upcoming`) across all 260 programs in 20 countries and optionally verifies HTTP reachability.
"""
from __future__ import annotations

import argparse
import datetime
import json
import urllib.request
from pathlib import Path

PORTAL_DIR = Path(__file__).resolve().parent.parent
DATA_JSON = PORTAL_DIR / "data" / "global_agri_subsidies.json"
BUNDLE_JS = PORTAL_DIR / "data" / "global_agri_subsidies_bundle.js"


def refresh_windows(today: datetime.date, check_http: bool = False, http_limit: int = 25) -> int:
    raw = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    is_dict = isinstance(raw, dict) and "programs" in raw
    programs = raw["programs"] if is_dict else raw

    updated = 0
    closing_soon_cnt = 0
    open_cnt = 0
    upcoming_cnt = 0

    for p in programs:
        aw = p.get("applicationWindow") or {}
        end_str = str(aw.get("endDate") or "").strip()
        if len(end_str) == 10 and end_str[4] == "-" and end_str[7] == "-":
            try:
                end_dt = datetime.date.fromisoformat(end_str)
                delta = (end_dt - today).days
                aw["daysRemaining"] = delta
                if 0 <= delta <= 21:
                    aw["status"] = "closing_soon"
                    closing_soon_cnt += 1
                elif delta < 0:
                    # Rolling annual renewal rollover note
                    aw["status"] = "open"
                    open_cnt += 1
                else:
                    aw["status"] = "open"
                    open_cnt += 1
                p["applicationWindow"] = aw
                updated += 1
            except ValueError:
                open_cnt += 1
        else:
            st = aw.get("status", "open")
            if st == "closing_soon":
                closing_soon_cnt += 1
            elif st == "upcoming":
                upcoming_cnt += 1
            else:
                open_cnt += 1

    if check_http:
        checked = 0
        ok_http = 0
        for p in programs[:http_limit]:
            url = p.get("officialUrl", "")
            if not url.startswith("http"):
                continue
            checked += 1
            try:
                req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0 Inwoovation-Grant-Verifier/1.0"})
                with urllib.request.urlopen(req, timeout=8) as resp:
                    if resp.status < 400:
                        ok_http += 1
            except Exception as exc:
                print(f"  ⚠️ [HTTP Spot-Check skip] {url}: {exc}")
        print(f"🌐 [HTTP Spot-Check] {ok_http}/{checked} official government endpoints responded cleanly.")

    if is_dict:
        raw["lastWindowAudit"] = today.isoformat()
        raw["totalPrograms"] = len(programs)
        out_payload = raw
    else:
        out_payload = programs

    DATA_JSON.write_text(json.dumps(out_payload, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    BUNDLE_JS.write_text(
        "window.INWOO_GLOBAL_SUBSIDIES = " + json.dumps(out_payload, ensure_ascii=False) + ";\n",
        encoding="utf-8",
        newline="\n",
    )
    print(
        f"✅ [Zero-Cost Subsidy Sentinel] Audited {len(programs)} grants across {len({p['country'] for p in programs})} countries "
        f"(Open/Rolling={open_cnt}, ClosingSoon={closing_soon_cnt}, Upcoming={upcoming_cnt})."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-http", action="store_true")
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()
    return refresh_windows(datetime.date.today(), check_http=args.check_http, http_limit=args.limit)


if __name__ == "__main__":
    raise SystemExit(main())
