"""Pure helpers for the yesterday check (no API calls, easy to test)."""

# Share of a day's Bookings* that is in Google the morning after (measured 2026-12-07:
# one nightly upload ~10:48pm ET brings ~90%; the rest arrives the next night).
COMPLETE = 0.9


def upload_status(summaries, day: str):
    """summaries: {conversion action name: [dailySummaries rows]}.
    Returns {name: (uploaded count, failed count)} for uploads dated `day` (account time)."""
    out = {}
    for name, rows in summaries.items():
        ok = bad = 0
        for r in rows:
            if str(r.get("uploadDate", ""))[:10] == day:
                ok += int(r.get("successfulCount", 0))
                bad += int(r.get("failedCount", 0))
        out[name] = (ok, bad)
    return out


def flags(day_bk: float, same_day_last_week_bk: float, uploads: dict):
    """Warnings for the header. uploads: output of upload_status."""
    w = []
    for name, (ok, bad) in sorted(uploads.items()):
        if ok == 0:
            w.append(f"No {name} upload logged for that night: bookings will read low until it runs.")
        elif bad:
            w.append(f"{name}: {bad} row(s) failed in that night's upload ({ok} succeeded).")
    if same_day_last_week_bk >= 10 and day_bk < 0.5 * same_day_last_week_bk:
        w.append(f"Bookings* {day_bk:.0f} vs {same_day_last_week_bk:.0f} the same day last week: "
                 f"check the upload before judging performance.")
    return w


def estimate(bk: float, complete: float = COMPLETE) -> float:
    """Expected final Bookings* for a day that is ~`complete` in."""
    return bk / complete if complete else bk


def cpb(cost: float, bk: float):
    return cost / bk if bk else None
