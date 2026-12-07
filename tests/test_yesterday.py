from paidmedia.yesterday.check import cpb, estimate, flags, upload_status


def test_upload_status_and_flags():
    s = {"api": [{"uploadDate": "2026-12-05 21:33:35.9", "successfulCount": "82", "failedCount": "1"},
                 {"uploadDate": "2026-12-04 20:42:02.6", "successfulCount": "101"}],
         "web client": [{"uploadDate": "2026-12-05 22:48:29.5", "successfulCount": "272"}]}
    assert upload_status(s, "2026-12-05") == {"api": (82, 1), "web client": (272, 0)}
    w = flags(140, 150, upload_status(s, "2026-12-05"))
    assert len(w) == 1 and "api: 1 uploaded row(s) failed" in w[0]
    u = upload_status(s, "2026-12-06")
    w = flags(8, 24, u)
    assert len(w) == 2 and "No conversion uploads" in w[0] and "same day last week" in w[1]
    assert flags(140, 150, {"api": (40, 0), "web client": (0, 0)}) == []


def test_estimate_and_cpb():
    assert round(estimate(90, 0.9)) == 100
    assert cpb(1000, 4) == 250 and cpb(1000, 0) is None
