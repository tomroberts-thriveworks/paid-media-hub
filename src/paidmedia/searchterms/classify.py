"""Search-term intent rules for the weekly check.

Google matches psychiatry and therapy searches to each other's keywords; we don't.
Rules (Tom, 2026-12):
- Psychiatry campaigns never serve therapy searches, mixed ones included
  ("psychiatrist and therapist near me" belongs to the therapy campaigns).
- Therapy (talk-only) campaigns never serve psychiatry or medication searches.
- Generic medical, informational and job searches are off target everywhere.
- Person names may be Thriveworks providers: flag them for review, never auto-block.

All words match whole words (negative keywords don't use close variants, so
plurals and spellings are listed out).
"""
import re

from ..negatives.sculpt import has_term, norm
from ..negatives.themes import VOCAB

THERAPY = sorted(set(VOCAB["therapist"] + VOCAB["counseling"] + VOCAB["psychologist"] + [
    "psychotherapy", "psychotherapist", "psychotherapists", "couple", "couples", "marriage", "marital",
    "relationship", "emdr", "dbt", "cbt"]) - {"counsel", "psychological"})

DRUGS = sorted("""abilify adderall amitriptyline aripiprazole atomoxetine bupropion buspar buspirone celexa
citalopram concerta cymbalta desvenlafaxine duloxetine effexor escitalopram fluoxetine focalin gabapentin
guanfacine hydroxyzine lamictal lamotrigine latuda lexapro lithium methylphenidate mirtazapine nortriptyline
olanzapine paroxetine paxil pristiq propranolol prozac qelbree quetiapine remeron rexulti risperidone ritalin
seroquel sertraline strattera trazodone trintellix venlafaxine viibryd vilazodone vortioxetine vraylar vyvanse
wellbutrin zoloft zyprexa doxepin antidepressant antidepressants ssri ssris snri""".split())

PSYCHIATRY = VOCAB["psychiatry"] + [
    "psych", "medication", "medications", "meds", "med management", "prescribe", "prescribes", "prescribing",
    "prescription", "prescriptions", "pmhnp", "psychiatric nurse practitioner", "telepsychiatry"] + DRUGS

# Words that make a term "unrelated" in any campaign. Exact-only ones are generic as a whole search.
GENERIC_MEDICAL = ["primary care", "urgent care", "physical therapy", "physical therapist", "speech therapy",
                   "speech therapist", "occupational therapy", "occupational therapist", "esa letter",
                   "chiropractor", "dentist", "dermatologist", "pediatrician", "hospital", "emergency room"]
GENERIC_EXACT = ["doctor", "doctors", "doctor near me", "doctors near me", "doctor office near me",
                 "doctors office near me", "doctor offices near me", "doctors offices near me",
                 "family doctor near me", "family doctors near me", "physician near me"]
INFORMATIONAL = ["what is", "what are", "what does", "what do", "why", "how to", "how do", "side effects", "vs", "versus",
                 "symptoms", "signs", "definition", "meaning", "examples", "worksheet", "worksheets", "quotes",
                 "quiz", "test", "stages", "levels", "level", "traits", "dosage", "mg", "withdrawal", "list"]
# Looking for care, even when phrased as a question ("how to get an adhd prescription").
SEEKING = ["how to find", "how to get", "how to see", "how do i find", "how do i get", "where to find",
           "where to get", "where can i"]
JOBS = ["jobs", "job", "salary", "career", "careers", "hiring", "license", "licensure", "degree", "school",
        "schools", "certification", "ceu", "ceus", "internship"]
CREDENTIALS = ["dr", "md", "phd", "psyd", "lcsw", "lpc", "lmft", "lmhc", "np", "pa c", "dnp", "aprn"]
MENTAL_HEALTH = ["mental health", "behavioral health", "mental", "anxiety", "depression", "adhd", "bipolar",
                 "ptsd", "ocd", "schizophrenia", "autism", "panic", "insomnia", "grief", "trauma"]


def first(term, words):
    """First listed word/phrase found in the term (whole-word), or None."""
    for w in words:
        if has_term(term, w):
            return w
    return None


def classify(term: str):
    """Return (intent, trigger). trigger is the word that decided the intent."""
    t = norm(term)
    if w := first(t, JOBS):
        return "jobs", w
    if (w := first(t, INFORMATIONAL)) and not first(t, SEEKING):
        return "informational", w
    p, th = first(t, PSYCHIATRY), first(t, THERAPY)
    if p and th:
        return "mixed", th
    if p:
        return "psychiatry", p
    if th and not first(t, GENERIC_MEDICAL):
        return "therapy", th
    if t in GENERIC_EXACT:
        return "generic_medical", t
    if w := first(t, GENERIC_MEDICAL):
        return "generic_medical", w
    if w := first(t, CREDENTIALS):
        return "provider_name", w
    if w := first(t, MENTAL_HEALTH):
        return "mental_health", w
    return "other", None


def campaign_type(name: str):
    n = name.lower()
    if "_brd_" in n:
        return "brand"
    if re.search(r"psychmedication|psych_geo|psychiatry|_psych", n):
        return "psychiatry"
    return "therapy"


# What a campaign of each type should do with each intent.
WRONG = {"psychiatry": {"therapy", "mixed"}, "therapy": {"psychiatry", "mixed"}}
OFF_TARGET = {"generic_medical", "informational", "jobs"}
REVIEW = {"provider_name"}
SHARED_LIST = {"psychiatry": "Therapy Terms | Exclude Psych-only Campaigns",
               "therapy": "Psychiatry Terms | Exclude Talk-Only Campaigns"}


def verdict(ctype: str, intent: str, trigger, term: str):
    """Return (verdict, negative_text, match, where). where is 'list:<name>' or 'campaign'."""
    if ctype == "brand":
        return "ok", None, None, None
    if intent in WRONG.get(ctype, ()):
        word = trigger
        if ctype == "therapy" and intent == "mixed":
            word = first(norm(term), PSYCHIATRY)
        return "wrong_campaign", word, "PHRASE", "list:" + SHARED_LIST[ctype]
    if intent == "generic_medical":
        exact = norm(term) in GENERIC_EXACT
        return "off_target", norm(term) if exact else trigger, "EXACT" if exact else "PHRASE", "campaign"
    if intent in ("informational", "jobs"):
        return "off_target", trigger, "PHRASE", "campaign"
    if intent in REVIEW:
        return "review", None, None, None
    return "ok", None, None, None


def blocked(term: str, negatives) -> bool:
    """True if any (text, match) negative already blocks this search term."""
    t = norm(term)
    words = set(t.split())
    for text, match in negatives:
        n = norm(text)
        if match == "EXACT" and t == n:
            return True
        if match == "PHRASE" and has_term(t, n):
            return True
        if match == "BROAD" and set(n.split()) <= words:
            return True
    return False
