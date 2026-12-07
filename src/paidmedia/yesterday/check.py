"""Pure helpers for the yesterday check (no API calls, easy to test)."""

# Share of a day's Bookings* that is in Google the morning after (measured 2026-12-07 from one
# snapshot: Dec 3 was ~90% in by Dec 4 evening, complete by Dec 5).
COMPLETE = 0.9


def upload_status(summaries, day: str):
    """summaries: {upload source: [dailySummaries rows]} from offline_conversion_upload_client_summary
    (one row per day per source; the time on it is when Google tallied the day, not each upload).
    Returns {source: (uploaded count, failed count)} for rows dated `day` (account time)."""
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
    if uploads and not any(ok for ok, _ in uploads.values()):
        w.append("No conversion uploads logged for that day yet (summaries can trail by a few hours): "
                 "bookings may read low.")
    for name, (ok, bad) in sorted(uploads.items()):
        if bad:
            w.append(f"{name}: {bad} uploaded row(s) failed that day ({ok} succeeded).")
    if same_day_last_week_bk >= 10 and day_bk < 0.5 * same_day_last_week_bk:
        w.append(f"Bookings* {day_bk:.0f} vs {same_day_last_week_bk:.0f} the same day last week: "
                 f"check the upload before judging performance.")
    return w


def estimate(bk: float, complete: float = COMPLETE) -> float:
    """Expected final Bookings* for a day that is ~`complete` in."""
    return bk / complete if complete else bk


def cpb(cost: float, bk: float):
    return cost / bk if bk else None
