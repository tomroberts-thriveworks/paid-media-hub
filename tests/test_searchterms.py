from paidmedia.searchterms.classify import blocked, campaign_type, classify, verdict


def test_intents():
    assert classify("online psychiatrist near me")[0] == "psychiatry"
    assert classify("lexapro psychiatrist")[0] == "psychiatry"
    assert classify("therapist near me")[0] == "therapy"
    assert classify("psychiatrist and therapist near me") == ("mixed", "therapist")
    assert classify("physical therapy near me")[0] == "generic_medical"
    assert classify("doctors near me") == ("generic_medical", "doctors near me")
    assert classify("ptsd doctors near me")[0] != "generic_medical"     # mental-health qualifier
    assert classify("wellbutrin side effects") == ("informational", "side effects")
    assert classify("therapist jobs")[0] == "jobs"
    assert classify("dr scott crowder wilmington nc")[0] == "provider_name"
    assert classify("what do therapists do")[0] == "informational"
    assert classify("mental health near me")[0] == "mental_health"


def test_campaign_types():
    assert campaign_type("GGL_NBD_GSE_Region_PsychMedication_LC") == "psychiatry"
    assert campaign_type("GGL_NBD_PMAX_Psychiatry") == "psychiatry"
    assert campaign_type("GGL_NBD_GSE_Psych_GEO_California") == "psychiatry"
    assert campaign_type("GGL_NBD_GSE_Geo_Michigan") == "therapy"
    assert campaign_type("GGL_NBD_PMAX_TalkTherapy V2") == "therapy"
    assert campaign_type("GGL_BRD_GSE_National") == "brand"


def test_verdicts():
    assert verdict("psychiatry", "mixed", "therapist", "psychiatrist and therapist near me")[:2] == (
        "wrong_campaign", "therapist")
    assert verdict("therapy", "mixed", "therapist", "psychiatrist and therapist near me")[1] == "psychiatrist"
    assert verdict("therapy", "psychiatry", "psychiatrist", "psychiatrist near me")[3].startswith("list:Psychiatry")
    assert verdict("psychiatry", "generic_medical", "doctors near me", "doctors near me")[1:3] == (
        "doctors near me", "EXACT")
    assert verdict("psychiatry", "provider_name", "dr", "dr jane doe")[0] == "review"
    assert verdict("therapy", "therapy", "therapist", "therapist near me")[0] == "ok"


def test_blocked():
    negs = {("therapist", "PHRASE"), ("doctors near me", "EXACT"), ("side effects", "BROAD")}
    assert blocked("psychiatrist and therapist near me", negs)
    assert not blocked("psychiatrist and therapists near me", negs)      # negatives have no close variants
    assert blocked("doctors near me", negs) and not blocked("psychiatric doctors near me", negs)
    assert blocked("effects side of zoloft", negs)


def test_care_seeking_questions_are_not_informational():
    assert classify("how to get an adhd prescription")[0] == "psychiatry"
    assert classify("how to find a psychiatrist")[0] == "psychiatry"
    assert classify("how to help someone with depression")[0] == "informational"
