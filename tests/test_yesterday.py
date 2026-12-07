from paidmedia.yesterday.check import cpb, estimate, flags, upload_status


def test_upload_status_and_flags():
    s = {"Event 1": [{"uploadDate": "2026-12-05 22:48:28.3", "successfulCount": "33", "failedCount": "1"},
                     {"uploadDate": "2026-12-04 22:48:24.9", "successfulCount": "39"}],
         "Event 4": [{"uploadDate": "2026-12-05 10:48:29.6", "successfulCount": "95"}]}
    assert upload_status(s, "2026-12-05") == {"Event 1": (33, 1), "Event 4": (95, 0)}
    u = upload_status(s, "2026-12-06")
    assert u == {"Event 1": (0, 0), "Event 4": (0, 0)}
    w = flags(8, 24, u)
    assert len(w) == 3 and "No Event 1 upload" in w[0] and "same day last week" in w[2]
    assert flags(140, 150, {"Event 1": (40, 0), "Event 4": (100, 0)}) == []


def test_estimate_and_cpb():
    assert round(estimate(90, 0.9)) == 100
    assert cpb(1000, 4) == 250 and cpb(1000, 0) is None
