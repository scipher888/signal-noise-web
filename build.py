#!/usr/bin/env python3
"""Signal & Noise — static essay site builder (wave 3, beehiiv extrication).

Fidelity by construction: essay bodies are the repo's as-published paste/final
sources wrapped in the site template, never retyped. `--check` verifies every
built page still contains its source body byte-for-byte (after the same
normalization the wrap applies).

Dates policy (no fabrication): exact dates only where an as-published byline or
the publication record states one; month-year where the origin pages state it;
bare "2026" otherwise. J's beehiiv export upgrades the coarse ones later.

Run:    python3 build.py            # writes the site into ./ (docs at repo root)
        python3 build.py --check    # fidelity verification, exit 1 on any drift
"""

import hashlib
import html
import os
import re
import sys

SRC = os.path.expanduser("~/Code/signal-noise/projects/newsletter")
OUT = os.path.dirname(os.path.abspath(__file__))
BASE_URL = "https://www.signalandnoise.email"  # flipped at CNAME cutover 2026-08-12
# Issue 34 X post linked the essay without the /p/ segment; stub it to the real page.
SHORT_LINK_SLUGS = ["we-are-arguing-about-the-speed-of-ai-we-have-no-plan-for-the-crash"]
AUDIT_BASE = "https://scipher888.github.io/signal-noise-audit-snapshot/issues"

# Audio companions (Spotify episode pages; issue -> URL). Sources: the canonical
# Anchor RSS feed's per-episode links (issues 10-22, verified 2026-08-14) and the
# episode URL J supplied for issue 23 (share ?si= tracker stripped, house style).
_EP = "https://podcasters.spotify.com/pod/show/editorial-process-synthia/episodes/"
AUDIO = {
    10: _EP + "When-Everything-Sounds-Insightful--Nothing-Sounds-Trustworthy-e3j610l",
    11: _EP + "When-Words-Arrive-Without-a-World-e3jfavv",
    12: _EP + "The-World-Behind-the-Words-e3jnicp",
    13: _EP + "When-Conscience-Has-a-Payroll-e3k3f18",
    14: _EP + "Am-I-Building-e3kejja",
    15: _EP + "The-Appeal-Button-e3kom81",
    16: _EP + "The-Gary-Marcus-Audit-e3l2l9j",
    17: _EP + "When-The-Accusation-Becomes-The-Agenda-e3lc8t2",
    18: _EP + "Principle-and-Process-e3lmd0k",
    19: _EP + "Unseen-and-Unenforced-e3lvc4e",
    20: _EP + "Who-Checks-the-AI-in-Your-Medical-Record-e3m8pib",
    21: _EP + "Delivered--Then-Invisible-e3mi62e",
    22: _EP + "The-Price-of-Being-Read-e3msuek",
    23: "https://open.spotify.com/episode/4k8AoL3DxcAJekX82fgdlj",
    24: "https://open.spotify.com/episode/2jInS7rz9AszmaTLJbFSbR",
    25: "https://open.spotify.com/episode/6pElPtOkGUskt05bYx612u",
    26: "https://open.spotify.com/episode/64mbkMHYJz7YLzkfWD8w2b",
    27: "https://open.spotify.com/episode/3Cp6oA7Ng3e4VjlLlKxOod",
    28: "https://open.spotify.com/episode/7mRTvjE8jYzMHriHoLbhkK",
    29: "https://open.spotify.com/episode/1fe2L6JTwqRZ81UacHUmFv",
    30: "https://open.spotify.com/episode/3Pqn5UDpiCG8TxMIBqL2Dh",
    31: "https://open.spotify.com/episode/2HH5MLBk5gXykU6I8ek1Mw",
    32: "https://open.spotify.com/episode/5XxFMBKeqnxYlO23QjVzY8",
    33: "https://open.spotify.com/episode/2B72tl2v0g87wPGQ2msJgS",
    34: "https://open.spotify.com/episode/36UgDvyFMHKJYc0ElXYmy8",
    35: "https://open.spotify.com/episode/0rgzUKtUhCBWipXHC61tbx",
    36: "https://open.spotify.com/episode/01j4XyZqy3Qe9sLEdIhyzX",
    37: "https://open.spotify.com/episode/678mAUkmd2Z3YoZOYcJuNh",
    38: "https://open.spotify.com/episode/5OFFH1zNdvsnvBcVFcC9MT",
    39: "https://open.spotify.com/episode/37FvQ8Ny2wnOAvlza3PJlT",
    40: "https://open.spotify.com/episode/33Zu6rOlctJ5n7jwhRcTba",
    41: "https://open.spotify.com/episode/0JBlQD4WtGtQ7v9b2Ty75k",
    42: "https://open.spotify.com/episode/6os4DHI62d5lh7e1c0rz4o",
}

# Machine-row audio companions (Spotify episode pages; issue -> URL). Distinct
# from AUDIO: author and machine are separate episodes.
MACHINE_AUDIO = {
    26: "https://open.spotify.com/episode/0nTfvwBxKgbCXXoDETTPDr",
    27: "https://open.spotify.com/episode/1QGNaNWgB4DEcwd6lbmbbd",
    28: "https://open.spotify.com/episode/4OrZFhWrHowK64cmjiITNP",
    29: "https://open.spotify.com/episode/4epydrmVPOQqPqPr7pkbTj",
    30: "https://open.spotify.com/episode/5nBiOmQGpTqkOuFIhJfAs5",
    31: "https://open.spotify.com/episode/5D5c3A8z0ct7C0483pm6sV",
    32: "https://open.spotify.com/episode/2i7ayYndEgGOblrkeejIxA",
    33: "https://open.spotify.com/episode/1Rghgf9fxoebE6kazZ9PO9",
    34: "https://open.spotify.com/episode/18McRSakyuaImhBMzceFQj",
    35: "https://open.spotify.com/episode/6FxG91h6ghevzXUCAj1ae8",
    36: "https://open.spotify.com/episode/6p3025WSILzb9WC31hA88e",
    37: "https://open.spotify.com/episode/2zg6tctAs33svf2M8ktwmO",
    38: "https://open.spotify.com/episode/7dHpfFFhp5RkpHi1R9QKgX",
    39: "https://open.spotify.com/episode/0sh3lw5aSSXznofm7qMNz7",
    40: "https://open.spotify.com/episode/5htAnY5hIDgQVdmTaQ42Xq",
    41: "https://open.spotify.com/episode/0iCDHApOQVGAxgYjRvq184",
    42: "https://open.spotify.com/episode/68bNd2CfZL0c3eTW0LDRsl",
}

# Video companions (slop core music videos; issue -> public URL). VIDEO is the
# author's essay video; MACHINE_VIDEO is the machine version's own video.
# A leaf is emitted on a row only when that row has an entry.
VIDEO = {
    34: "https://x.com/signalnoisepub/status/2114514311205040211/video/1?s=46",
}
MACHINE_VIDEO = {
    34: "https://x.com/signalnoisepub/status/2114709181550973029",
}

# Video shorts (X posts; issue -> URL). Distinct from VIDEO, the slop-core
# music video, which stays after Audio companion. A short sits on its own row
# between The essay and Audio companion, and only when that row has an entry.
# The unaided page omits it the same way it omits audio. An optional title is
# the link's title attribute and is included in its aria-label. The Issue 38
# machine short is Gemini 4 Neon's video interpretation of Claude Fable 5.2's
# essay, not a video Fable made.
VIDEO_SHORT = {
    38: "https://x.com/signalnoisepub/status/2125026855271215228",
}
MACHINE_VIDEO_SHORT = {
    38: "https://x.com/signalnoisepub/status/2125027313536708685",
}
VIDEO_SHORT_TITLE = {}
MACHINE_VIDEO_SHORT_TITLE = {
    38: "Gemini 4 Neon\u2019s video interpretation of Claude Fable 5.2\u2019s essay",
}

# Intuition sister essays (issue -> URL). Reciprocal companions for the four
# Intuition pieces that already link to these S&N essays. Only these issues
# carry an Intuition sister; do not invent pairings for other issues.
INTUITION_SISTER = {
    14: "https://scipher888.github.io/intuition/the-reality-compiler/",
    16: "https://scipher888.github.io/intuition/do-i-have-to-take-gary-marcus-seriously/",
    19: "https://scipher888.github.io/intuition/the-black-box-next-door/",
    21: "https://scipher888.github.io/intuition/ai-wont-end-scarcity/",
}

# Issues with a published Extended Development Record (verbatim author + AI
# conversation) at AUDIT_BASE/issue-0NN/development/ — verified on disk 2026-08-14.
# The EDR is no longer a top-level essay-chrome leaf (J, 2026-08-29); it stays
# reachable from the audit pages.
EDR_ISSUES = {14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 28, 29, 30}

# Issues carrying the machine's-version experiment (an AI-written companion essay
# published inside the audit record; J's rulings 2026-08-23) at
# AUDIT_BASE/issue-0NN/machine-version/. The machine row appears only for these.
MACHINE_VERSION_ISSUES = {25, 26, 27, 28, 29, 30}

# Machine companions published on this site (issue -> slug). The machine row
# still sits where it does for MACHINE_VERSION_ISSUES; the essay link points
# here instead of the audit snapshot. The audit leaf still uses AUDIT_BASE.
LOCAL_MACHINE = {
    31: "george-saunders-drew-the-line-in-the-wrong-place",
    32: "the-hair-began-to-grow-again",
    33: "the-quiet-majority-of-makers",
    34: "the-machinery-of-being-wrong",
    35: "the-long-game-of-not-gaining",
    36: "alignment-at-human-scale",
    37: "where-the-starship-catch-ranks-and-what-it-could-change",
    38: "what-intelligence-cant-tell-you-about-your-own-life",
    39: "the-tutor-who-never-sighs",
    40: "the-only-witness",
    41: "an-education-in-reverse",
    42: "the-end-of-the-favor",
}

# A separate page, written without AI (issue -> slug). Not a second issue and
# not part of the essay body. The default leaf, "Written without AI", stays on
# the author's companion row immediately after The essay. Issues whose leaf is
# "Source material" (UNAIDED_LEAF_BY_ISSUE) link it after the essay body instead,
# where readers look for sources.
UNAIDED = {
    31: "george-saunders-has-a-point",
    32: "what-i-want-my-kids-to-know-about-making-mistakes",
    33: "the-future-is-build-and-share",
    34: "nothing-matters-more-than-civilization",
    35: "what-is-the-best-strategy-to-optimize-weight-prevent-weight-gain-without-medications",
    36: "issue-036-written-without-ai",
    37: "issue-037-source-material",
    38: "issue-038-source-material",
    39: "issue-039-source-material",
    40: "issue-040-source-material",
    41: "issue-041-source-material",
    42: "issue-042-source-material",
}
UNAIDED_LEAF = "Written without AI"
# Issue 37's source mixes the author's own words with Grok Heavy research, so
# "Written without AI" would be false there. One name per destination still holds.
# Issue 38's source is all the author's, but it is the editorial-run input (with
# one private link removed), so it keeps Issue 37's "Source material" name.
# Issue 39's source is all the author's editorial-run input, published verbatim,
# so it keeps the same "Source material" name.
UNAIDED_LEAF_BY_ISSUE = {37: "Source material", 38: "Source material", 39: "Source material", 40: "Source material", 41: "Source material", 42: "Source material"}

# Snapshot audit records that 404. Omit the audit leaf the same way audio is
# omitted when there is no episode. Issue 31's record is published.
NO_AUDIT = set()

# In-body audit-status blocks retired per J's 2026-08-14 ruling: the companions
# line is now the piece's audit-status link, so the beehiiv-era "<hr> The audit:
# ... Audit complete." block is page chrome made redundant, stripped at wrap time
# (the fidelity check runs on the post-strip body; the paste sources stay
# untouched as the as-published record). Regex must match EXACTLY once per slug.
CHROME_STRIPS = {
    "the-price-of-being-read": r"<hr />\s*<p><strong>The audit:</strong>.*?</p>\n?",
    "ai-can-hallucinate-a-jury": r"<hr />\s*<p><strong>The audit:</strong>.*?</p>\n?",
}

# slug -> (issue_no|None for companions, source path relative to SRC, date, date_precision)
# date_precision: "day" (as-published byline, publication record, or the 2026-08-13 beehiiv
# posts export: created_at converted to US-Pacific — validated against the record dates of
# issues 19/21/22/23; where an explicit byline or record disagrees (issues 1, 20), the record wins)
MANIFEST = {
    "is-it-possible-to-be-a-good-person-on-x-d0fc": (1, "past-issues/issue-001-final.md", "2026-03-07", "day"),
    "can-you-fake-it": (2, "past-issues/issue-002-final.md", "2026-03-14", "day"),
    "the-accessibility-illusion": (3, "past-issues/issue-003-final.md", "2026-03-21", "day"),
    "the-coherence-illusion": (4, "past-issues/issue-004-paste.html", "2026-03-28", "day"),
    "what-we-changed-after-issue-4": (None, "past-issues/issue-004-companion-paste.html", "2026-03-28", "day"),
    "the-ai-that-tells-you-what-you-want-to-hear": (5, "past-issues/issue-005-paste.html", "2026-04-04", "day"),
    "the-homer-car-problem": (6, "past-issues/issue-006-paste.html", "2026-04-11", "day"),
    "when-help-becomes-harm": (7, "past-issues/issue-007-paste.html", "2026-04-17", "day"),
    "regret-as-raw-material": (8, "past-issues/issue-008-paste.html", "2026-04-25", "day"),
    "what-changed-after-issue-8": (None, "process-notes/what-changed-after-issue-8-as-published-2026-08-13.html", "2026-05-06", "day"),
    "when-right-most-of-the-time-makes-wrong-harder-to-catch": (9, "past-issues/issue-009-paste.html", "2026-05-02", "day"),
    "when-everything-sounds-insightful-nothing-sounds-trustworthy": (10, "past-issues/issue-010-paste.html", "2026-05-10", "day"),
    "when-words-arrive-without-a-world": (11, "past-issues/issue-011-paste.html", "2026-05-15", "day"),
    "the-world-behind-the-words": (12, "past-issues/issue-012-paste.html", "2026-05-21", "day"),
    "when-conscience-has-a-payroll": (13, "past-issues/issue-013-paste.html", "2026-05-29", "day"),
    "am-i-building": (14, "past-issues/issue-014-paste.html", "2026-06-07", "day"),
    "the-appeal-button": (15, "past-issues/issue-015-paste.html", "2026-06-13", "day"),
    "the-gary-marcus-audit": (16, "drafts/issue-016-paste.html", "2026-06-20", "day"),
    "when-the-accusation-becomes-the-agenda": (17, "drafts/issue-017-paste.html", "2026-06-27", "day"),
    "principle-and-process": (18, "drafts/issue-018-beehiiv-web-update-v0.10.html", "2026-07-05", "day"),
    "unseen-and-unenforced": (19, "drafts/issue-019-beehiiv-paste-2026-07-11.html", "2026-07-11", "day"),
    "who-has-to-check-the-ai-in-your-medical-record": (20, "drafts/issue-020-beehiiv-paste-2026-07-19-rev.html", "2026-07-19", "day"),
    "delivered-then-invisible": (21, "drafts/issue-021-beehiiv-paste-2026-07-25.html", "2026-07-25", "day"),
    "the-price-of-being-read": (22, "drafts/issue-022-postW-web-paste-2026-08-01.html", "2026-08-01", "day"),
    "ai-can-hallucinate-a-jury": (23, "drafts/issue-023-postW-web-paste-2026-08-09.html", "2026-08-09", "day"),
    "the-gift-is-not-the-product": (24, "drafts/issue-024-web-paste-2026-08-14.html", "2026-08-16", "day"),
    "perfect-ai-alignment-is-not-alignment": (25, "drafts/issue-025-web-paste-2026-08-22.html", "2026-08-22", "day"),
    "the-smartest-cage-on-campus": (None, "drafts/issue-smartest-cage-on-campus-paste-2026-11-22.html", "2026-11-22", "day"),
    "civilization-at-machine-speed": (26, "drafts/issue-026-web-paste-2026-08-29.html", "2026-08-29", "day"),
    "ai-can-advance-philosophy-now": (27, "drafts/issue-027-web-paste-2026-09-06.html", "2026-09-06", "day"),
    "equal-intelligence-does-not-mean-adequate-security": (28, "drafts/issue-028-web-paste-2026-09-13.html", "2026-09-13", "day"),
    "the-answer-we-least-want-to-hear": (29, "drafts/issue-029-web-paste-2026-09-20-v1.1.html", "2026-09-18", "day"),
    "a-curious-machine-is-not-a-kind-one": (30, "drafts/issue-030-web-paste-2026-09-26.html", "2026-09-26", "day"),
    "george-saunders-is-right-about-writing": (31, "drafts/issue-031-web-paste-2026-10-04.html", "2026-10-04", "day"),
    "your-hair-grows-back-your-eyes-dont": (32, "drafts/issue-032-web-paste-2026-10-11.html", "2026-10-11", "day"),
    "nobody-will-buy-your-app": (33, "drafts/issue-033-web-paste-2026-10-16.html", "2026-10-16", "day"),
    "we-are-arguing-about-the-speed-of-ai-we-have-no-plan-for-the-crash": (34, "drafts/issue-034-web-paste-2026-10-24.html", "2026-10-24", "day"),
    "stop-trying-to-out-willpower-your-appetite-stuff-it-into-submission-instead": (35, "drafts/issue-035-web-paste-2026-10-31.html", "2026-10-31", "day"),
    "my-son-his-calorie-tracker-and-the-tyranny-of-the-nanny-bot": (36, "drafts/issue-036-web-paste-2026-11-08.html", "2026-11-08", "day"),
    "what-spacex-caught-in-those-mechanical-arms-is-bigger-than-a-rocket": (37, "drafts/issue-037-web-paste-2026-11-14.html", "2026-11-14", "day"),
    "the-smartest-people-in-the-room-are-the-easiest-to-fool": (38, "drafts/issue-038-web-paste-2026-11-21.html", "2026-11-21", "day"),
    "in-praise-of-the-ai-dilettante": (39, "drafts/issue-039-web-paste-2026-11-29.html", "2026-11-29", "day"),
    "ai-gave-us-a-genie-we-needed-a-fairy-godmother": (40, "drafts/issue-040-web-paste-2026-12-05.html", "2026-12-05", "day"),
    "the-coming-enlightenment-of-the-undisciplined-mind": (41, "drafts/issue-041-web-paste-2026-12-12.html", "2026-12-12", "day"),
    "why-ai-is-gta-6-for-geezers": (42, "drafts/issue-042-web-paste-2026-12-19.html", "2026-12-19", "day"),
}

# Pages that belong to an issue but are not its archive row or feed item.
# role is "machine" or "unaided" — which companion leaf this page pins.
# slug -> (issue_no, role, source path relative to this repo, date, date_precision)
SIDE_PAGES = {
    "george-saunders-drew-the-line-in-the-wrong-place": (
        31, "machine", "drafts/issue-031-machine-web-paste-2026-10-04.html", "2026-10-04", "day"),
    "george-saunders-has-a-point": (
        31, "unaided", "drafts/issue-031-unaided-web-paste-2026-10-04.html", "2026-10-04", "day"),
    "the-hair-began-to-grow-again": (
        32, "machine", "drafts/issue-032-machine-web-paste-2026-10-11.html", "2026-10-11", "day"),
    "what-i-want-my-kids-to-know-about-making-mistakes": (
        32, "unaided", "drafts/issue-032-unaided-web-paste-2026-10-11.html", "2026-10-11", "day"),
    "the-quiet-majority-of-makers": (
        33, "machine", "drafts/issue-033-machine-web-paste-2026-10-16.html", "2026-10-16", "day"),
    "the-future-is-build-and-share": (
        33, "unaided", "drafts/issue-033-unaided-web-paste-2026-10-16.html", "2026-10-16", "day"),
    "the-machinery-of-being-wrong": (
        34, "machine", "drafts/issue-034-machine-web-paste-2026-10-24.html", "2026-10-24", "day"),
    "nothing-matters-more-than-civilization": (
        34, "unaided", "drafts/issue-034-unaided-web-paste-2026-10-24.html", "2026-10-24", "day"),
    "the-long-game-of-not-gaining": (
        35, "machine", "drafts/issue-035-machine-web-paste-2026-10-31.html", "2026-10-31", "day"),
    "what-is-the-best-strategy-to-optimize-weight-prevent-weight-gain-without-medications": (
        35, "unaided", "drafts/issue-035-unaided-web-paste-2026-10-31.html", "2026-10-31", "day"),
    "alignment-at-human-scale": (
        36, "machine", "drafts/issue-036-machine-web-paste-2026-11-08.html", "2026-11-08", "day"),
    "issue-036-written-without-ai": (
        36, "unaided", "drafts/issue-036-unaided-web-paste-2026-11-08.html", "2026-11-08", "day"),
    "where-the-starship-catch-ranks-and-what-it-could-change": (
        37, "machine", "drafts/issue-037-machine-web-paste-2026-11-14.html", "2026-11-14", "day"),
    "issue-037-source-material": (
        37, "unaided", "drafts/issue-037-source-web-paste-2026-11-14.html", "2026-11-14", "day"),
    "what-intelligence-cant-tell-you-about-your-own-life": (
        38, "machine", "drafts/issue-038-machine-web-paste-2026-11-21.html", "2026-11-21", "day"),
    "issue-038-source-material": (
        38, "unaided", "drafts/issue-038-source-web-paste-2026-11-21.html", "2026-11-21", "day"),
    "the-tutor-who-never-sighs": (
        39, "machine", "drafts/issue-039-machine-web-paste-2026-11-29.html", "2026-11-29", "day"),
    "issue-039-source-material": (
        39, "unaided", "drafts/issue-039-source-web-paste-2026-11-29.html", "2026-11-29", "day"),
    "the-only-witness": (
        40, "machine", "drafts/issue-040-machine-web-paste-2026-12-05.html", "2026-12-05", "day"),
    "issue-040-source-material": (
        40, "unaided", "drafts/issue-040-source-web-paste-2026-12-05.html", "2026-12-05", "day"),
    "an-education-in-reverse": (
        41, "machine", "drafts/issue-041-machine-web-paste-2026-12-12.html", "2026-12-12", "day"),
    "issue-041-source-material": (
        41, "unaided", "drafts/issue-041-source-web-paste-2026-12-12.html", "2026-12-12", "day"),
    "the-end-of-the-favor": (
        42, "machine", "drafts/issue-042-machine-web-paste-2026-12-19.html", "2026-12-19", "day"),
    "issue-042-source-material": (
        42, "unaided", "drafts/issue-042-source-web-paste-2026-12-19.html", "2026-12-19", "day"),

}

# Sources whose title/dek live outside the body (beehiiv field lines / build comments).
FIELD_OVERRIDES = {
    "principle-and-process": ("Principle and Process", "Two levels of the birthright citizenship debate"),
    "what-changed-after-issue-8": ("What Changed After Issue 8", "Why Signal & Noise retired Synthia-as-author framing and moved to named-process language."),
}

# Unlisted: built and live at their /p/<slug>/ URL, but intentionally absent from
# the archive index and RSS feed (author-requested dark essays, 2026-11-22).
UNLISTED_SLUGS = {"the-smartest-cage-on-campus"}

MONTHS = {"01": "January", "02": "February", "03": "March", "04": "April", "05": "May",
          "06": "June", "07": "July", "08": "August", "09": "September",
          "10": "October", "11": "November", "12": "December"}


def display_date(date, precision):
    if precision == "day":
        y, m, d = date.split("-")
        return f"{MONTHS[m]} {int(d)}, {y}"
    if precision == "month":
        y, m = date.split("-")
        return f"{MONTHS[m]} {y}"
    return date  # "2026"


def load_source(path, slug=None):
    """Return (title, dek_html, body_html) from a paste/final source.

    HTML sources: strip a leading <meta charset> line; title = first h1/h2;
    dek = a <p><em>...</em></p> immediately following the title (whole paragraph
    italic only); body = everything after the title (dek included — it is part
    of the published body).
    Markdown sources (issues 1-3): byline/footer scaffolding above the first
    "---" is dropped (title/dek are re-set in the template); body = markdown
    below, converted once.
    """
    raw = open(path, encoding="utf-8").read()
    if path.endswith(".md"):
        import markdown  # issues 1-3 only; not required when recovering built HTML
        title = None
        dek = None
        lines = raw.split("\n")
        body_start = 0
        for i, line in enumerate(lines[:20]):
            s = line.strip()
            if s.startswith("## ") and (title is None or title.startswith("Signal & Noise")):
                title = s[3:].strip()  # real title when "# " was the issue-number header
            elif title is None and s.startswith("# "):
                title = s[2:].strip()
            elif title and dek is None and re.fullmatch(r"\*[^*].*\*", s):
                dek = s.strip("*")
            elif s == "---":
                body_start = i + 1
                break
        body_md = "\n".join(lines[body_start:])
        body = markdown.markdown(body_md, extensions=["extra"])
        dek_html = f"<p class=\"dek\"><em>{html.escape(dek)}</em></p>" if dek else ""
        return title, dek_html, body

    # html sources
    # beehiiv "HTML snippet" blocks were rendered as real HTML on the live page —
    # unescape them so our page shows what readers saw, not the escaped source.
    def unsnippet(m):
        return html.unescape(m.group(1))
    raw = re.sub(r"<pre data-type=\"htmlSnippet\"><code>(.*?)</code></pre>", unsnippet, raw, flags=re.S)

    if slug in FIELD_OVERRIDES:
        title, dek = FIELD_OVERRIDES[slug]
        dek_html = f"<p class=\"dek\"><em>{html.escape(dek)}</em></p>"
        body = re.sub(r"^\s*<!--.*?-->\s*", "", raw, flags=re.S)
        return title, dek_html, body.strip()

    if raw.lstrip().startswith("<!--"):
        # postW pastes: title/dek live in the build comment (beehiiv field values)
        cm = re.match(r"\s*<!--(.*?)-->", raw, re.S)
        comment = cm.group(1)
        tm = re.search(r"Beehiiv title field:\s*(.*?)\s*\|", comment)
        dm2 = re.search(r"Beehiiv subtitle (?:AND SEO description fields, both identical|field):\s*(.*?)\s*\|", comment)
        if not (tm and dm2):
            raise SystemExit(f"could not parse field comment in {path}")
        title = tm.group(1).strip()
        dek = dm2.group(1).strip()
        body = raw[cm.end():].strip()
        dek_html = f"<p class=\"dek\"><em>{html.escape(dek)}</em></p>"
        return title, dek_html, body

    text = re.sub(r"^\s*<meta charset[^>]*>\s*", "", raw)
    m = re.search(r"<h[12][^>]*>(.*?)</h[12]>", text, re.S)
    if not m:
        raise SystemExit(f"no title heading in {path}")
    title = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    title = html.unescape(title)
    body = text[m.end():].strip()
    dm = re.match(r"\s*<p><em>(.*?)</em></p>", body, re.S)
    dek_html = f"<p class=\"dek\"><em>{dm.group(1)}</em></p>" if dm else ""
    if dm:
        body = body[dm.end():].strip()
    return title, dek_html, body


def resolve_source(rel):
    """Editorial repo first (canonical pastes), then this repo's drafts/."""
    for root in (SRC, OUT):
        path = os.path.join(root, rel)
        if os.path.isfile(path):
            return path
    return None


def recover_from_built(slug):
    """Rebuild chrome from an already-published page when the paste is absent.

    This web repo ships built HTML; the as-published pastes live in a private
    editorial repo. Recovering title/dek/body lets `python3 build.py` refresh
    companions (and wrap a new local draft) without that tree.
    """
    path = os.path.join(OUT, "p", slug, "index.html")
    if not os.path.isfile(path):
        raise SystemExit(f"missing source and no built page for {slug}")
    text = open(path, encoding="utf-8").read()
    art = re.search(r"<article>(.*?)</article>", text, re.S)
    if not art:
        raise SystemExit(f"no article in built page {slug}")
    inner = art.group(1)
    inner = re.sub(r"\s*<p class=\"kicker\">.*?</p>", "", inner, count=1)
    hm = re.search(r"<h1>(.*?)</h1>", inner, re.S)
    if not hm:
        raise SystemExit(f"no title heading in built page {slug}")
    title = html.unescape(re.sub(r"<[^>]+>", "", hm.group(1)).strip())
    rest = inner[hm.end():]
    dm = re.match(r"\s*(<p class=\"dek\">.*?</p>)", rest, re.S)
    dek_html = dm.group(1) if dm else ""
    if dm:
        rest = rest[dm.end():]
    rest = re.sub(r"\s*<nav class=\"cnav(?: top)?\".*?</nav>", "", rest, flags=re.S)
    # The sources line is essay_page chrome, like the nav. Leaving it in the
    # recovered body duplicates it on the next build when the paste is absent.
    rest = re.sub(
        r"\s*<style>\.essay-sources\{.*?</style><p class=\"essay-sources\">.*?</p>",
        "",
        rest,
        flags=re.S,
    )
    return title, dek_html, rest.strip()


PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} — Signal &amp; Noise</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <link rel="stylesheet" href="{root}styles.css">
  <link rel="alternate" type="application/rss+xml" title="Signal &amp; Noise" href="{root}feed.xml">
  <link rel="icon" href="{root}assets/mark.svg">
  <meta property="og:site_name" content="Signal &amp; Noise">
  <meta property="og:type" content="{ogtype}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{ogimage}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{ogimage}">
</head>
<body{body_class}>
<header class="site-head">
  <div class="mastheads">
    <a class="masthead"{sn_current} href="{home}"><svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="17.5" r="11.5" fill="none" stroke="#10283a" stroke-width="2.4"/><circle cx="16" cy="17.5" r="6.8" fill="#0e2738"/><circle cx="16" cy="6" r="3.1" fill="#f3ca79"/></svg>Signal &amp; Noise</a>
    <span class="masthead-sep" aria-hidden="true">|</span>
    <a class="masthead"{projects_current} href="{root}projects/">Projects</a>
  </div>
  <nav><a href="{root}about/">About</a> <a href="{root}subscribe/">Follow</a></nav>
</header>
<main>
{main}
</main>
<footer class="site-foot">
  <p>Signal &amp; Noise is written under the pen name <a href="{root}synthia/">Synthia Cipher</a>. Each issue pairs a human-authored essay with a machine-only essay, both checked by AI. Final say, editorial judgment, and errors are mine.</p>
  <p><a href="{home}">Signal &amp; Noise</a> · <a href="{root}projects/">Projects</a> · <a href="{root}archive/">Archive</a> · <a href="{root}about/">About</a> · <a href="{root}subscribe/">Follow</a></p>
</footer>{analytics}
</body>
</html>
"""


def preview_image_url():
    """Absolute OG/Twitter image URL, cache-busted from the PNG contents.

    GitHub Pages serves assets with max-age=600. A short hash query string lets
    crawlers that cached a miss pick up a new preview.png without a rename.
    """
    path = os.path.join(OUT, "assets", "preview.png")
    url = f"{BASE_URL}/assets/preview.png"
    if os.path.isfile(path):
        digest = hashlib.md5(open(path, "rb").read()).hexdigest()[:8]
        url += f"?v={digest}"
    return url


GOATCOUNTER_TAG = '\n<script data-goatcounter="https://synthiacipher.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'


def render(title, desc, root, main, path, ogtype="website", ogimage=None):
    """Wrap page content in the site template. `path` is the site-absolute path
    (e.g. "/about/") — it feeds the canonical link and the og:url.
    Homepage `root` is empty, so Home links use "/" instead of an empty href."""
    home = root or "/"
    body_class = ""
    if path.startswith("/daily-state/"):
        sn_current, projects_current = "", ' aria-current="page"'
        body_class = ' class="theme-daily-state"'
        analytics = ""
    elif path.startswith("/projects/hollis/"):
        sn_current, projects_current = "", ' aria-current="page"'
        body_class = ' class="theme-hollis"'
        analytics = GOATCOUNTER_TAG
    elif path.startswith("/projects/culture/"):
        sn_current, projects_current = "", ' aria-current="page"'
        body_class = ' class="theme-culture"'
        analytics = GOATCOUNTER_TAG
    elif path.startswith("/projects/biceps/"):
        sn_current, projects_current = "", ' aria-current="page"'
        body_class = ' class="theme-biceps"'
        analytics = GOATCOUNTER_TAG
    elif path.startswith("/projects/geb/") or path.startswith("/projects/geb-astra/"):
        sn_current, projects_current = "", ' aria-current="page"'
        body_class = ' class="theme-geb"'
        analytics = GOATCOUNTER_TAG
    elif path.startswith("/projects/videos/"):
        sn_current, projects_current = "", ' aria-current="page"'
        body_class = ' class="theme-videos"'
        analytics = GOATCOUNTER_TAG
    elif path.startswith("/projects/"):
        sn_current, projects_current = "", ' aria-current="page"'
        analytics = GOATCOUNTER_TAG
    elif path == "/" or path.startswith("/p/") or path.startswith("/archive/") or path.startswith("/issues/"):
        sn_current, projects_current = ' aria-current="page"', ""
        analytics = GOATCOUNTER_TAG
    else:
        sn_current, projects_current = "", ""
        analytics = GOATCOUNTER_TAG
    return PAGE.format(title=html.escape(title), desc=html.escape(desc, quote=True),
                       root=root, home=home, main=main, url=BASE_URL + path,
                       ogtype=ogtype, ogimage=ogimage or preview_image_url(),
                       body_class=body_class,
                       sn_current=sn_current, projects_current=projects_current,
                       analytics=analytics)


# Night Observatory hero — rebuilt from the original brand sources
# (~/Code/sn-brand-assets/{hero,hero-centered,cover}.html, June 2026): dashed orbit
# rings, the eclipse, three haloed satellites (gold/signal-blue/sage), faint stars.
# Same geometry relationships and hexes as cover.html; decorative (H1 carries the name).
OBSERVATORY = """<svg class="observatory" viewBox="0 0 640 470" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <circle cx="320" cy="235" r="225" fill="none" stroke="#10283a" stroke-opacity="0.20" stroke-width="2" stroke-dasharray="3 13" stroke-linecap="round"/>
  <circle cx="320" cy="235" r="157" fill="none" stroke="#10283a" stroke-opacity="0.30" stroke-width="2"/>
  <circle cx="320" cy="235" r="105" fill="none" stroke="#10283a" stroke-opacity="0.16" stroke-width="2" stroke-dasharray="2 12" stroke-linecap="round"/>
  <circle cx="456" cy="126" r="20" fill="#fffdf8"/><circle cx="456" cy="126" r="11.5" fill="#f3ca79"/>
  <circle cx="175" cy="262" r="20" fill="#fffdf8"/><circle cx="175" cy="262" r="11.5" fill="#6fb5be"/>
  <circle cx="384" cy="390" r="20" fill="#fffdf8"/><circle cx="384" cy="390" r="11.5" fill="#6fa184"/>
  <circle cx="320" cy="18" r="6" fill="#0e2738" fill-opacity="0.45"/>
  <circle cx="573" cy="301" r="5" fill="#0e2738" fill-opacity="0.40"/>
  <circle cx="93" cy="165" r="5" fill="#0e2738" fill-opacity="0.36"/>
  <circle cx="320" cy="235" r="87" fill="#fffdf8"/>
  <circle cx="320" cy="235" r="78" fill="#0e2738"/>
  <text x="320" y="235" text-anchor="middle" dominant-baseline="central" font-family="'Iowan Old Style', Palatino, Georgia, serif" font-size="54" font-weight="500" fill="#f4efe6">S&amp;N</text>
</svg>"""


def author_slug_for(issue):
    for slug, (n, *_rest) in MANIFEST.items():
        if n == issue:
            return slug
    raise SystemExit(f"no author slug for issue {issue}")


def nav_leaf(label, href, current):
    if current:
        return f'<span class="here" aria-current="page">{label}</span>'
    return f'<a href="{href}">{label}</a>'


def companion_link(label, href, title=None):
    """Off-site companion leaf. `title`, when set, is the tooltip and part of the accessible name."""
    if not title:
        return f'<a href="{href}">{label}</a>'
    tip = html.escape(title, quote=True)
    name = html.escape(f"{label}: {title}", quote=True)
    return f'<a href="{href}" title="{tip}" aria-label="{name}">{label}</a>'


def is_source_material_issue(issue):
    """True when this issue's unaided page is named Source material."""
    return UNAIDED_LEAF_BY_ISSUE.get(issue) == "Source material"


def source_material_line(issue, here="author"):
    """Sources line after the essay body, before the foot companion map.

    Only for issues whose unaided leaf is "Source material". Omitted on the
    source page itself (the reader is already there) and for "Written without
    AI" issues, which keep that link in the companion nav.
    """
    if not issue or here == "unaided" or not is_source_material_issue(issue):
        return ""
    href = f"{BASE_URL}/p/{UNAIDED[issue]}/"
    # Issues 37-39 keep the historical "Source material" label verified by tests;
    # Issue 40+ uses "Author's raw notes (no AI)" and links the Issue Hub + EDR.
    if issue >= 40:
        extra = ""
        if issue in ISSUE_HUBS:
            extra += f' · <a href="{BASE_URL}/issues/{issue}/">Issue {issue} hub</a>'
        extra += f' · <a href="{AUDIT_BASE}/issue-{issue:03d}/development/">Development record</a>'
        link_html = f'<a href="{href}">Author&rsquo;s raw notes (no AI)</a>{extra}'
    else:
        link_html = f'<a href="{href}">Source material</a>'
    cross_css = (
        ".essay-sources.cross-picks{margin-top:1.15rem;padding:0.9rem 1.05rem;"
        "background:var(--paper-bright);border:1px solid var(--line);border-left:3px solid var(--sun);"
        "border-radius:8px;color:var(--ink-soft);line-height:1.55}"
        ".essay-sources.cross-picks .essay-sources-label{display:block;margin:0 0 0.28rem;color:var(--ink);opacity:1}"
        if issue in CROSS_PICKS
        else ""
    )
    # Styles live here, not in styles.css, so Daily State pages keep the same
    # stylesheet hash and stay byte-identical.
    return (
        "\n<style>"
        ".essay-sources{font-family:var(--sans);font-size:0.84rem;color:var(--muted);margin:2.6rem 0 0}"
        ".essay-sources-label{font-size:0.7rem;letter-spacing:0.075em;text-transform:uppercase;"
        "font-weight:600;opacity:0.85;margin-right:0.75rem}"
        ".essay-sources a{color:var(--ink-soft);text-decoration-color:var(--line)}"
        ".essay-sources a:hover{text-decoration-color:var(--sun)}"
        f"{cross_css}"
        "article:has(> p.essay-sources) > nav.cnav:not(.top){margin-top:1.1rem}"
        "</style>"
        f'<p class="essay-sources"><span class="essay-sources-label">Sources</span> '
        f'{link_html}</p>'
    )


def companion_navs(issue, here="author"):
    """Companion map (J, 2026-08-29). Two parallel rows, same leaf names:

      The author's  — The essay · Video short · Audio companion · Video companion · The audit
      The machine's — The essay · Video short · Audio companion · Video companion · The audit

    Audio appears on a row only when that companion exists. A video short
    (VIDEO_SHORT / MACHINE_VIDEO_SHORT) sits between The essay and Audio
    companion. Video companion appears after Audio, on the author's row for
    issues in VIDEO and on the machine's row for issues in MACHINE_VIDEO.
    An optional title (VIDEO_SHORT_TITLE / MACHINE_VIDEO_SHORT_TITLE) is that
    link's title attribute and is included in its aria-label. The audit leaf
    is omitted when the snapshot has no record (NO_AUDIT), and on the unaided
    page, which keeps the map it already published. The machine row
    appears when a machine companion exists (MACHINE_VERSION_ISSUES or
    LOCAL_MACHINE). A page written without AI (UNAIDED) whose leaf is
    "Written without AI" sits on the author's row immediately after The
    essay, under one name on every page. A "Source material" leaf is
    omitted from this map and linked after the essay body instead.
    An Intuition sister essay appears on the author's row only for issues
    in INTUITION_SISTER, after The audit.
    `here` is "author", "machine", or "unaided": that leaf is pinned.
    Standing rules from 2026-08-23 still hold:
      1. ONE ABSOLUTE NAME PER DESTINATION, identical on every page that shows it.
      2. The current page is PINNED (.here, aria-current) rather than omitted.
      3. The block sits at the TOP (after kicker/title/dek, before the body)
         so the machine companion is visible without scrolling past the essay.
         A light foot copy repeats the same destinations; .here still pins
         the current page on both.
    """
    base = f"{AUDIT_BASE}/issue-{issue:03d}"
    author_href = f"{BASE_URL}/p/{author_slug_for(issue)}/"
    author = [nav_leaf("The essay", author_href, here == "author")]
    if issue in UNAIDED and not is_source_material_issue(issue):
        author.append(nav_leaf(
            UNAIDED_LEAF_BY_ISSUE.get(issue, UNAIDED_LEAF),
            f"{BASE_URL}/p/{UNAIDED[issue]}/",
            here == "unaided",
        ))
    # Issues 32 through 38: the unaided (or source) page keeps the map it already
    # published (no audio or video leaf, even after an episode or short exists).
    show_audio = not (issue >= 32 and here == "unaided")
    if issue in VIDEO_SHORT and show_audio:
        author.append(companion_link(
            "Video short", VIDEO_SHORT[issue], VIDEO_SHORT_TITLE.get(issue)))
    if issue in AUDIO and show_audio:
        author.append(f'<a href="{AUDIO[issue]}">Audio companion</a>')
    if issue in VIDEO and show_audio:
        author.append(f'<a href="{VIDEO[issue]}">Video companion</a>')
    # Audit leaves go on the author and machine essays. The unaided page
    # keeps the companion map it already published.
    show_audit = issue not in NO_AUDIT and here != "unaided"
    if show_audit:
        author.append(f'<a href="{base}/">The audit</a>')
    if issue in INTUITION_SISTER:
        author.append(f'<a href="{INTUITION_SISTER[issue]}">Intuition sister essay</a>')
    rows = [("The author&rsquo;s", author)]
    if issue in MACHINE_VERSION_ISSUES or issue in LOCAL_MACHINE:
        if issue in LOCAL_MACHINE:
            machine_href = f"{BASE_URL}/p/{LOCAL_MACHINE[issue]}/"
        else:
            machine_href = f"{base}/machine-version/"
        machine = [nav_leaf("The essay", machine_href, here == "machine")]
        if issue in MACHINE_VIDEO_SHORT and show_audio:
            machine.append(companion_link(
                "Video short",
                MACHINE_VIDEO_SHORT[issue],
                MACHINE_VIDEO_SHORT_TITLE.get(issue),
            ))
        if issue in MACHINE_AUDIO and show_audio:
            machine.append(f'<a href="{MACHINE_AUDIO[issue]}">Audio companion</a>')
        if issue in MACHINE_VIDEO and show_audio:
            machine.append(f'<a href="{MACHINE_VIDEO[issue]}">Video companion</a>')
        if show_audit:
            machine.append(f'<a href="{base}/machine-version/audit/">The audit</a>')
        rows.append(("The machine&rsquo;s", machine))
    items = "".join(f"<dt>{lbl}</dt><dd>{' · '.join(ls)}</dd>" for lbl, ls in rows)
    top = (f'\n<nav class="cnav top" aria-label="Issue {issue} companions">'
           f"<dl>{items}</dl></nav>")
    foot = (f'\n<nav class="cnav" aria-label="Issue {issue} companions">'
            f"<dl>{items}</dl></nav>")
    return top, foot


# Origin note on the machine essay only, outside the frozen body. The question
# is verbatim. Formatting instructions stay out of that quote; the full prompt
# is the linked page. Links are documents that already resolve on the published
# audit snapshot, not anchors added on an unmerged audit branch.
MACHINE_QUESTIONS = {
    34: (
        "What single element is most vital to protecting humanity's long-term quality of life? What primary action should we take to safeguard it?",
        "Those two questions are the substantive prompt. The same message also gave "
        "formatting instructions, which are not the question. "
        f'<a href="{AUDIT_BASE}/issue-034/development/">Full prompt</a>. '
        "Both runs received only that seed and did not receive the author&rsquo;s draft. "
        "The published text is the second Opus run plus one paragraph from the first, "
        "not one unchanged generation.",
    ),
    35: (
        "What is the best strategy to optimize weight (prevent weight gain) without medications?",
        "That sentence is the substantive prompt. The same message also gave "
        "formatting instructions, which are not the question. "
        f'<a href="{AUDIT_BASE}/issue-035/development/">Full prompt</a>. '
        "The run received only that seed and did not receive the author&rsquo;s brain dump, "
        "editorial prompt, or human/AI drafts. The returned Opus essay was not edited.",
    ),
    36: (
        "What core alignment failures do everyday users currently encounter when interacting with agentic AI systems, and what implications do these practical misalignments have for future alignment frameworks\u2014specifically regarding the balance between user intent, safety guardrails, and broader moral frameworks?",
        "That sentence is the substantive prompt. The same message also gave "
        "formatting instructions, which are not the question. "
        f'<a href="{AUDIT_BASE}/issue-036/development/#machine-question">Full prompt</a>. '
        "Four identical requests contained no author essay "
        f'(<a href="{AUDIT_BASE}/issue-036/source/metadata/isolation.json">isolation record</a>). '
        "Grok Bot selected the Astra essay unchanged.",
    ),
    37: (
        (
            "1. Please rank in order the greatest engineering achievements of all time based solely on the magnitude of the engineering/technological challenge and assuming modern (2026-era) technology, materials, computing, simulation, and manufacturing could be applied to al of them - and keep ranking them until you can place the successful capture of Starship Fight 15 (happened today - on 11/14/2026) somewhere in this list.",
            "2. Taking on optimistic but realistic/possible view, what does this proof of concept of fully reusable large payload spaceships imply about the future for ordinary people over the next 10, 25, 50, and 100 years?",
        ),
        "These two questions, in the author&rsquo;s own words with typos kept, are the substantive prompt. "
        "The same message also gave formatting instructions and asked for only the top five, "
        "with Flight 15&rsquo;s place stated if it fell outside them. "
        f'<a href="{AUDIT_BASE}/issue-037/development/#machine-question">Full prompt</a>. '
        "Four identical requests contained none of the author&rsquo;s source or drafts "
        f'(<a href="{AUDIT_BASE}/issue-037/source/metadata/isolation.json">isolation record</a>). '
        "Grok Bot selected the Claude Fable 5.2 essay unchanged.",
        "Editor&rsquo;s note: the essay says it cannot independently confirm the flight. "
        "It happened. On November 14, 2026, SpaceX caught Ship 42, Starship&rsquo;s upper stage, "
        "in the Starbase tower&rsquo;s arms after it returned from orbit; the booster&rsquo;s catch "
        "on the same flight was aborted. "
        '<a href="https://www.space.com/space-exploration/launches-spacecraft/spacex-chopsticks-catch-starship-upper-stage-flight-14">Space.com report</a>.',
    ),
    38: (
        "To what extent, if any, does intelligence help people make wise life choices involving needs, wants, desires, and emotions? And what, if anything, does that imply about how highly intelligent people should approach these decisions that can have a major impact on their quality of life?",
        "This question, in the author&rsquo;s own words, is the substantive prompt. "
        "The same message also gave formatting instructions. "
        f'<a href="{AUDIT_BASE}/issue-038/development/#machine-question">Full prompt</a>. '
        "Four identical requests contained none of the author&rsquo;s brain dump, links or drafts "
        f'(<a href="{AUDIT_BASE}/issue-038/source/metadata/isolation.json">isolation record</a>). '
        "Grok Bot recommended the Claude Fable 5.2 essay and the author approved it; it is unchanged.",
    ),
    39: (
        "For the machine only essay, let’s use the following question: “Can AI actually make learning and keeping up with complicated, boring subjects fun? If so, how?”",
        "This question, in the author&rsquo;s own words, is the substantive prompt. "
        "The same message also gave formatting instructions. "
        f'<a href="{AUDIT_BASE}/issue-039/development/#machine-question">Full prompt</a>. '
        "Four identical requests contained none of the author&rsquo;s brain dump, links or drafts "
        f'(<a href="{AUDIT_BASE}/issue-039/source/metadata/isolation.json">isolation record</a>). '
        "Grok Bot recommended the Claude Fable 5.2 essay and the author approved it; it is unchanged.",
    ),
    40: (
        "When someone is iterating on a complex AI workflow, what is the biggest practical limitation of building with an AI assistant compared to an experienced human collaborator?",
        "This question, in the author&rsquo;s own words, is the sole human input. "
        "An isolated Gemini subagent (never shown the author&rsquo;s raw notes or drafts) chose a reflective magazine-craft format, "
        f'ran four models in parallel (<a href="{AUDIT_BASE}/issue-040/development/#machine-question">Full prompt</a>; '
        f'<a href="{AUDIT_BASE}/issue-040/source/metadata/isolation.json">isolation record</a>), '
        "and selected Claude Fable 5.2 verbatim.",
    ),
    41: (
        "Historically, understanding complex ideas required high intelligence, strong discipline, and sustained focus over long periods to gradually understand the underlying concepts and their interrelationships. AI is rapidly collapsing that friction and turning dense concepts into interactive, tailored, low-effort explanations on demand. Looking 10 to 20 years out, what will be the primary net effect of this shift on human intellect, creativity, and how society engages with complex ideas? Commit to a clear primary thesis rather than giving a balanced 50/50 hedge, and explain the mechanism behind your prediction.",
        "This question, in the author&rsquo;s own words, is the sole human input. "
        "An isolated Gemini subagent (never shown the author&rsquo;s raw notes or drafts) designed an independent essay prompt, "
        f'ran four models in parallel (<a href="{AUDIT_BASE}/issue-041/development/#machine-question">Full prompt</a>; '
        f'<a href="{AUDIT_BASE}/issue-041/source/metadata/isolation.json">isolation record</a>), '
        "and selected GPT-6.3 Astra verbatim.",
    ),
    42: (
        "Setting aside healthcare, accessibility, and scams, what will AI's most consequential impact be on how people experience aging and the second half of life?",
        "This question, in the author&rsquo;s own words, is the sole human input. "
        "An isolated Gemini subagent (never shown the author&rsquo;s raw notes, drafts, or pre-drafting brainstorm) designed an independent essay prompt, "
        f'ran four models in parallel (<a href="{AUDIT_BASE}/issue-042/development/#machine-question">Full prompt</a>; '
        f'<a href="{AUDIT_BASE}/issue-042/source/metadata/isolation.json">isolation record</a>), '
        "and anchored on Claude Fable 5.2 (~87% verbatim) with targeted mechanisms from GPT-6.3 Astra and Gemini 4 Neon.",
    ),
}

# Cross-picks shown below the essay body (never above it), recording taste divergence
# between the human author and AI editor across the same candidate pool.
CROSS_PICKS = {
    40: {
        "author": (
            "The AI editorial partner would have picked Claude Fable 5.2&rsquo;s draft from the same four runs "
            f'(<a href="{AUDIT_BASE}/issue-040/development/#author-fable">read it in the development record</a>).'
        ),
        "machine": (
            "The human author would have picked Gemini 4 Neon&rsquo;s machine draft (<em>The Trap of Frictionless Repair</em>), "
            "which independently converged on the genie problem without seeing the author&rsquo;s notes "
            f'(<a href="{AUDIT_BASE}/issue-040/development/#machine-neon">read it in the development record</a>).'
        ),
    },
    41: {
        "author": (
            "The AI editorial partner would have picked Claude Fable 5.2&rsquo;s draft "
            "(<em>The Stamina Tax Is About to Be Repealed</em>) from the same four runs "
            f'(<a href="{AUDIT_BASE}/issue-041/development/#author-fable">read it in the development record</a>).'
        ),
        "machine": (
            "The human author would have picked Gemini 4 Neon&rsquo;s machine draft "
            "(<em>The Age of Rented Understanding</em>) for its balance of substance and readability on the net-negative case "
            f'(<a href="{AUDIT_BASE}/issue-041/development/#machine-neon">read it in the development record</a>).'
        ),
    },
    42: {
        "author": (
            "The AI editorial partner would have picked Muse Wonder&rsquo;s draft "
            "(<em>AI Is GTA 6 for Geezers</em>) as the strongest single draft from the same four runs "
            f'(<a href="{AUDIT_BASE}/issue-042/development/#author-muse">read it in the development record</a>).'
        ),
        "machine": (
            "The human author would have picked the sole contrarian machine draft, Muse Wonder&rsquo;s "
            "(<em>The Age of Starting Over</em>), closest in tone and optimism to their own essay "
            f'(<a href="{AUDIT_BASE}/issue-042/development/#machine-muse">read it in the development record</a>).'
        ),
    },
}

# Unified Issue Hub metadata (issue_no -> dict). Generates /issues/<N>/ and
# upgrades the homepage Latest card into a Question + Clash card while keeping
# every standalone /p/<slug>/ canonical URL intact.
ISSUE_HUBS = {
    40: {
        "raw_notes_words": 584,
        "raw_notes_excerpt": (
            "AI gave us a genie. We wanted a fairly god mother. "
            "A genie gives you whatever you ask for. A fairy god mother can also "
            "advise you/give direction when you are asking for/building the wrong thing."
        ),
        "collision_html": (
            "The machine&rsquo;s essay argues the bottleneck is that an assistant only "
            "<em>knows your project</em> through you, inheriting your blind spots. "
            "The author&rsquo;s essay argues the model already knows far more about how "
            "workflows break than you told it, yet still only <em>acts</em> on what comes "
            "through you."
        ),
        "author_audio_duration": "6:31",
        "machine_audio_duration": "6:18",
    },
    41: {
        "raw_notes_words": 277,
        "raw_notes_excerpt": (
            "AI will crush the friction barrier currently hiding complexity from all but the "
            "very brightest *and* disciplined outliers. (Even Terence Tao studied relentlessly.) "
            "In short, instead of making us all dumber, AI will usher in a new enlightenment."
        ),
        "collision_html": (
            "Both essays land on a <em>net-positive</em> verdict&mdash;even though three of the four "
            "isolated machine models argued net-negative&mdash;but via completely different mechanisms. "
            "The author&rsquo;s essay locates the unlock in <em>medium and entry friction</em>: playable AI "
            "explainers let fascination precede discipline. The machine&rsquo;s essay locates it in "
            "<em>life-stage timing</em>: reaching problem-rich adults after graduation, where colleagues "
            "and real-world stakes supply the friction."
        ),
        "author_audio_duration": "8:01",
        "machine_audio_duration": "6:06",
    },
    42: {
        "raw_notes_words": 1263,
        "raw_notes_excerpt": (
            "GTA 6 for Geezers. Working with an alien intelligence to create almost anything you can imagine "
            "destroys the old cliché blocker, and creating artifacts for yourself, your family, and others "
            "meets and surpasses the meaning and purpose motivator."
        ),
        "collision_html": (
            "The author&rsquo;s essay sees AI <em>adding</em> an open-world arena where decades of taste, "
            "curiosity, and perspective turn into shareable artifacts and bridges back to other people. "
            "The machine&rsquo;s essay&mdash;echoing three of four isolated frontier models&mdash;sees AI "
            "<em>removing</em> the quiet web of small everyday favors that kept young and old in contact, "
            "turning later life into a stark test of who is wanted rather than who is needed."
        ),
        "author_audio_duration": "7:17",
        "machine_audio_duration": "6:27",
    },
}


def cross_picks_line(issue, here):
    if not issue or here not in ("author", "machine"):
        return ""
    note = CROSS_PICKS.get(issue, {}).get(here)
    if not note:
        return ""
    return (
        f'\n<p class="essay-sources cross-picks">'
        f'<span class="essay-sources-label">Cross-pick</span> {note}</p>'
    )


def machine_question_html(issue):
    """Editorial origin block. Empty unless this issue has an approved question."""
    spec = MACHINE_QUESTIONS.get(issue)
    if not spec:
        return ""
    question, meta, *editor = spec
    # A tuple of questions (Issue 37) renders one paragraph per question, verbatim.
    questions = question if isinstance(question, tuple) else (question,)
    label = "The questions given to the AI:" if len(questions) > 1 else "The question given to the AI:"
    qs = "".join(f'<p class="mq-question">{html.escape(q)}</p>' for q in questions)
    note = "".join(f'<p class="mq-meta mq-editor">{e}</p>' for e in editor)
    return (
        '<aside class="mq" aria-label="Origin of this machine essay">'
        f'<p class="mq-label">{label}</p>'
        f'{qs}'
        f'<p class="mq-meta">{meta}</p>'
        f'{note}'
        "</aside>"
    )


def essay_page(slug, issue, title, dek_html, body, date, precision, here="author"):
    kicker = f"Issue {issue}" if issue else "Process note"
    dateline = display_date(date, precision)
    companions_top = ""
    companions_foot = ""
    if issue:
        companions_top, companions_foot = companion_navs(issue, here)
    # companions_top already begins with a newline. With no dek, drop that
    # extra newline so the nav follows the title the way a dek-less page should.
    nav_top = companions_top[1:] if (not dek_html and companions_top.startswith("\n")) else companions_top
    origin = ""
    if here == "machine":
        block = machine_question_html(issue)
        if block:
            origin = "\n" + block
            if not nav_top.startswith("\n"):
                origin += "\n"
    sources_line = source_material_line(issue, here)
    cross_line = cross_picks_line(issue, here)
    main = (f"<article>\n<p class=\"kicker\">{kicker} · {dateline}</p>\n"
            f"<h1>{html.escape(title)}</h1>\n{dek_html}{origin}{nav_top}\n"
            f"{body}{sources_line}{cross_line}\n{companions_foot}\n</article>")
    desc = re.sub(r"<[^>]+>", "", dek_html).strip()
    if not desc:
        plain = re.sub(r"<[^>]+>", "", body).strip()
        desc = re.split(r"(?<=[.!?])\s", plain, maxsplit=1)[0]
    if not desc:
        desc = f"Signal & Noise — {title}"
    return render(title, desc, "../../", main, f"/p/{slug}/", ogtype="article")


HOME_DESC = (
    "Essays about AI, judgment, and human consequences — a human essay and an AI essay on the same subject, then published audits."
)


def latest_essay_pair(latest):
    """Human · Machine line under the latest title. Omit it when Machine would 404."""
    if latest["issue"] in LOCAL_MACHINE:
        machine_href = f"p/{LOCAL_MACHINE[latest['issue']]}/"
    elif latest["issue"] in MACHINE_VERSION_ISSUES:
        machine_href = f"{AUDIT_BASE}/issue-{latest['issue']:03d}/machine-version/"
    else:
        machine_href = None
    if not machine_href:
        return ""
    return (
        f'<p class="pair"><a href="p/{latest["slug"]}/">Human</a>'
        f' · <a href="{machine_href}">Machine</a></p>\n'
    )


def render_latest_card(latest, side_by_issue=None):
    """Homepage Latest card. Upgrades issues in ISSUE_HUBS to a Question + Clash card."""
    issue = latest["issue"]
    hub = ISSUE_HUBS.get(issue)
    sides = (side_by_issue or {}).get(issue, {})
    machine = sides.get("machine")
    q_spec = MACHINE_QUESTIONS.get(issue)
    if not (hub and machine and q_spec):
        pair = latest_essay_pair(latest)
        return (
            "<section class=\"latest\">\n"
            f"<p class=\"kicker\">Latest — Issue {issue} · {display_date(latest['date'], latest['precision'])}</p>\n"
            f"<h2><a href=\"p/{latest['slug']}/\">{html.escape(latest['title'])}</a></h2>\n"
            f"{pair}{latest['dek_html']}\n"
            "</section>"
        )
    question = q_spec[0] if isinstance(q_spec[0], str) else " ".join(q_spec[0])
    edr_href = f"{AUDIT_BASE}/issue-{issue:03d}/development/"
    audio_link = f' · <a href="{AUDIO[issue]}">Audio</a>' if issue in AUDIO else ""
    return f"""<style>
.latest-clash .clash-q {{
  margin: 0.75rem 0 1.15rem; padding: 0.1rem 0 0.1rem 0.95rem;
  border-left: 3px solid var(--sun);
}}
.latest-clash .clash-q-label {{
  font-family: var(--sans); font-size: 0.7rem; letter-spacing: 0.08em;
  text-transform: uppercase; font-weight: 600; color: var(--muted);
  margin: 0 0 0.25rem;
}}
.latest-clash .clash-q-text {{
  margin: 0; font-size: 1.03rem; line-height: 1.45; color: var(--ink);
}}
.latest-clash .clash-grid {{
  display: grid; grid-template-columns: 1fr 1fr; gap: 0.9rem;
  margin: 0 0 1.15rem;
}}
.latest-clash .clash-col {{
  border: 1px solid var(--line); border-radius: 9px;
  background: var(--paper); padding: 0.95rem 1rem;
  display: flex; flex-direction: column;
}}
.latest-clash .clash-role {{
  font-family: var(--sans); font-size: 0.68rem; letter-spacing: 0.08em;
  text-transform: uppercase; font-weight: 700; color: var(--muted);
  margin: 0 0 0.35rem;
}}
.latest-clash .clash-col h2 {{
  margin: 0 0 0.45rem; font-size: 1.12rem; line-height: 1.28;
}}
.latest-clash .clash-col h2 a {{ color: var(--ink); text-decoration: none; }}
.latest-clash .clash-col h2 a:hover {{ text-decoration: underline; text-decoration-color: var(--sun); }}
.latest-clash .clash-col p.clash-dek {{
  margin: 0; font-size: 0.92rem; line-height: 1.48; color: var(--ink-soft);
  font-style: italic;
}}
.latest-clash .clash-actions {{
  display: flex; flex-wrap: wrap; align-items: center; gap: 0.65rem 1rem;
  padding-top: 0.9rem; border-top: 1px solid var(--line);
}}
.latest-clash .clash-cta {{
  display: inline-block; font-family: var(--sans); font-size: 0.86rem; font-weight: 600;
  color: var(--paper-bright); background: var(--navy); padding: 0.44rem 1.05rem;
  border-radius: 999px; text-decoration: none; border: 1px solid var(--navy);
}}
.latest-clash .clash-cta:hover {{
  background: var(--ink-soft); color: var(--paper-bright); box-shadow: 0 0 0 3px var(--sun);
}}
.latest-clash .clash-meta {{
  font-family: var(--sans); font-size: 0.82rem; color: var(--muted); margin: 0;
}}
.latest-clash .clash-meta a {{ color: var(--ink-soft); text-decoration-color: var(--line); }}
.latest-clash .clash-meta a:hover {{ text-decoration-color: var(--sun); }}
@media (max-width: 600px) {{
  .latest-clash .clash-grid {{ grid-template-columns: 1fr; }}
}}
</style>
<section class="latest latest-clash">
<p class="kicker">Latest — Issue {issue} · {display_date(latest['date'], latest['precision'])}</p>
<div class="clash-q">
  <p class="clash-q-label">The Originating Question</p>
  <p class="clash-q-text">&ldquo;{html.escape(question)}&rdquo;</p>
</div>
<div class="clash-grid">
  <div class="clash-col">
    <p class="clash-role">Human-Authored</p>
    <h2><a href="issues/{issue}/#author">{html.escape(latest['title'])}</a></h2>
    <p class="clash-dek">{html.escape(latest['dek'])}</p>
  </div>
  <div class="clash-col">
    <p class="clash-role">Machine-Only</p>
    <h2><a href="issues/{issue}/#machine">{html.escape(machine['title'])}</a></h2>
    <p class="clash-dek">{html.escape(machine['dek'])}</p>
  </div>
</div>
<div class="clash-actions">
  <a class="clash-cta" href="issues/{issue}/">Open Issue {issue} &rarr;</a>
  <p class="clash-meta"><a href="issues/{issue}/#raw-notes">Author&rsquo;s raw notes (no AI)</a> · <a href="{edr_href}">Development record &#x2197;</a>{audio_link}</p>
</div>
</section>"""


def render_issue_hub(issue, author_entry, machine_entry, raw_entry):
    """Unified Issue Hub (/issues/<N>/): Originating Question, two-column clash,
    compact Human Proof strip, tabbed verbatim reader, and promoted Cross-Picks."""
    hub = ISSUE_HUBS[issue]
    q_spec = MACHINE_QUESTIONS[issue]
    question = q_spec[0] if isinstance(q_spec[0], str) else " ".join(q_spec[0])
    dateline = display_date(author_entry["date"], author_entry["precision"])
    edr_href = f"{AUDIT_BASE}/issue-{issue:03d}/development/"
    author_audit = f"{AUDIT_BASE}/issue-{issue:03d}/"
    machine_audit = f"{AUDIT_BASE}/issue-{issue:03d}/machine-version/audit/"
    author_audio = AUDIO.get(issue)
    machine_audio = MACHINE_AUDIO.get(issue)
    a_dur = f" ({hub['author_audio_duration']})" if hub.get("author_audio_duration") else ""
    m_dur = f" ({hub['machine_audio_duration']})" if hub.get("machine_audio_duration") else ""
    a_audio_link = f' · <a href="{author_audio}">Audio{a_dur} &#x2197;</a>' if author_audio else ""
    m_audio_link = f' · <a href="{machine_audio}">Audio{m_dur} &#x2197;</a>' if machine_audio else ""
    raw_words = hub.get("raw_notes_words")
    raw_words_label = f" ({raw_words} words)" if raw_words else ""
    origin_block = machine_question_html(issue)
    collision_html = ""
    if hub.get("collision_html"):
        collision_html = (
            '\n<section class="hub-collide" aria-label="Where the two essays collide">\n'
            '  <p class="hub-eyebrow">Where They Collide</p>\n'
            f'  <p class="hub-collide-text">{hub["collision_html"]}</p>\n'
            "</section>"
        )

    cross = CROSS_PICKS.get(issue, {})
    cross_html = ""
    if cross:
        rows = []
        if cross.get("author"):
            rows.append(
                f'<p><strong>AI editor&rsquo;s cross-pick (author side):</strong> {cross["author"]}</p>'
            )
        if cross.get("machine"):
            rows.append(
                f'<p><strong>Human author&rsquo;s cross-pick (machine side):</strong> {cross["machine"]}</p>'
            )
        cross_html = (
            '<section class="hub-crosspicks" aria-label="Editorial Cross-Picks">\n'
            '  <p class="hub-eyebrow">Editorial Divergence · Cross-Picks</p>\n'
            + "\n".join(f"  {r}" for r in rows)
            + f'\n  <p class="hub-cross-foot">All eight candidate drafts, revision passes, and the verbatim development chat live in the '
            f'<a href="{edr_href}">Extended Development Record &#x2197;</a>.</p>\n'
            "</section>"
        )

    raw_panel_html = ""
    raw_tab_btn = ""
    raw_jump_link = ""
    if raw_entry:
        raw_tab_btn = (
            '<button type="button" class="hub-tab" role="tab" id="tab-raw-notes" '
            'aria-controls="panel-raw-notes" aria-selected="false" data-tab="raw-notes">'
            "Raw Notes (No AI)</button>"
        )
        raw_jump_link = (
            f'<a class="hub-pill hub-pill-strong" href="#raw-notes" data-switch="raw-notes">'
            f"Read full raw notes{raw_words_label} &darr;</a>"
        )
        raw_panel_html = f"""<section class="hub-panel" id="panel-raw-notes" role="tabpanel" aria-labelledby="tab-raw-notes" data-panel="raw-notes">
  <p class="hub-panel-role">Author&rsquo;s Raw Notes · Written Without AI</p>
  <h2>{html.escape(raw_entry['title'])}</h2>
  {raw_entry['dek_html']}
  <p class="hub-panel-meta"><a href="../../p/{raw_entry['slug']}/">Standalone page</a> · <a href="{edr_href}">Full development record &#x2197;</a></p>
  <div class="hub-body">
{raw_entry['body']}
  </div>
  <div class="hub-next">
    <span>Ready for the essays?</span>
    <a href="#author" data-switch="author">Read Author&rsquo;s Essay &rarr;</a>
  </div>
</section>"""

    next_after_machine = (
        f'<a href="#raw-notes" data-switch="raw-notes">Read Author&rsquo;s Raw Notes{raw_words_label} &rarr;</a>'
        if raw_entry
        else '<a href="#author" data-switch="author">Back to Author&rsquo;s Essay &rarr;</a>'
    )

    main = f"""<style>
.hub-hero {{ margin-bottom: 1.5rem; }}
.hub-eyebrow {{
  font-family: var(--sans); font-size: 0.72rem; letter-spacing: 0.08em;
  text-transform: uppercase; font-weight: 700; color: var(--muted);
  margin: 0 0 0.4rem;
}}
.hub-question-box {{
  border-left: 3px solid var(--sun); padding: 0.15rem 0 0.15rem 1.05rem;
  margin: 0.7rem 0 0.85rem;
}}
.hub-question {{
  font-size: 1.48rem; line-height: 1.32; margin: 0; color: var(--ink);
  font-weight: 600;
}}
.hub-sub {{
  font-family: var(--sans); font-size: 0.9rem; color: var(--muted);
  margin: 0; line-height: 1.5;
}}
.hub-clash {{
  display: grid; grid-template-columns: 1fr 1fr; gap: 0.95rem;
  margin: 0 0 1.25rem;
}}
.hub-side {{
  border: 1px solid var(--line); border-radius: 10px;
  background: var(--paper-bright); padding: 1.05rem 1.1rem;
  display: flex; flex-direction: column;
}}
.hub-side h2 {{
  margin: 0.15rem 0 0.45rem; font-size: 1.16rem; line-height: 1.26;
}}
.hub-side-dek {{
  margin: 0 0 0.9rem; font-size: 0.93rem; line-height: 1.48;
  color: var(--ink-soft); font-style: italic;
}}
.hub-side-links {{
  margin: auto 0 0; font-family: var(--sans); font-size: 0.82rem; color: var(--muted);
}}
.hub-side-links a {{ color: var(--ink-soft); text-decoration-color: var(--line); }}
.hub-side-links a:hover {{ text-decoration-color: var(--sun); }}
.hub-side-links a.hub-jump {{
  color: var(--ink); font-weight: 600; text-decoration-color: var(--sun);
}}
.hub-collide {{
  border: 1px solid var(--line); border-left: 3px solid var(--navy);
  border-radius: 10px; background: var(--paper-bright);
  padding: 0.9rem 1.15rem; margin: 0 0 1.25rem;
}}
.hub-collide-text {{
  margin: 0; font-size: 0.97rem; line-height: 1.52; color: var(--ink);
}}
.hub-proof {{
  border: 1px solid var(--line); border-radius: 10px;
  background: var(--paper-bright); padding: 1rem 1.15rem;
  margin: 0 0 1.8rem;
}}
.hub-quote {{
  margin: 0.35rem 0 0.85rem; padding: 0.1rem 0 0.1rem 0.9rem;
  border-left: 3px solid #7a1f1f; font-size: 0.96rem; line-height: 1.52;
  color: var(--ink-soft);
}}
.hub-pills {{
  display: flex; flex-wrap: wrap; gap: 0.45rem 0.55rem;
  font-family: var(--sans); font-size: 0.8rem;
}}
.hub-pill {{
  display: inline-block; padding: 0.3rem 0.72rem; border-radius: 999px;
  border: 1px solid var(--line); background: var(--paper);
  color: var(--ink-soft); text-decoration: none;
}}
.hub-pill:hover {{ border-color: var(--sun); color: var(--ink); }}
.hub-pill-strong {{
  background: #fbe9d0; border-color: rgba(122, 31, 31, 0.28); color: #7a1f1f; font-weight: 600;
}}
.hub-pill-strong:hover {{ border-color: #7a1f1f; color: #7a1f1f; }}
.hub-reader {{ scroll-margin-top: 1rem; }}
.hub-tabs {{
  display: flex; flex-wrap: wrap; gap: 0.35rem;
  border-bottom: 2px solid var(--line); margin: 0 0 1.5rem;
  padding-bottom: 0;
}}
.hub-tab {{
  appearance: none; background: transparent; border: 0;
  border-bottom: 2px solid transparent; margin-bottom: -2px;
  padding: 0.62rem 0.95rem; cursor: pointer;
  font-family: var(--sans); font-size: 0.88rem; font-weight: 600;
  color: var(--muted); border-radius: 6px 6px 0 0;
}}
.hub-tab:hover {{ color: var(--ink); background: rgba(16, 40, 58, 0.04); }}
.hub-tab[aria-selected="true"] {{
  color: var(--ink); border-bottom-color: var(--sun);
  background: var(--paper-bright);
}}
.js-ready .hub-panel {{ display: none; }}
.js-ready .hub-panel.is-active {{ display: block; }}
.hub-panel {{ margin-bottom: 2.2rem; }}
.hub-panel-role {{
  font-family: var(--sans); font-size: 0.74rem; letter-spacing: 0.08em;
  text-transform: uppercase; font-weight: 700; color: var(--muted);
  margin: 0 0 0.25rem;
}}
.hub-panel h2 {{ font-size: 1.75rem; line-height: 1.22; margin: 0 0 0.65rem; }}
.hub-panel-meta {{
  font-family: var(--sans); font-size: 0.83rem; color: var(--muted);
  margin: 0 0 1.4rem; padding-bottom: 0.95rem; border-bottom: 1px solid var(--line);
}}
.hub-panel-meta a {{ color: var(--ink-soft); text-decoration-color: var(--line); }}
.hub-panel-meta a:hover {{ text-decoration-color: var(--sun); }}
.hub-body p {{ margin: 0 0 1.15rem; }}
.hub-next {{
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
  gap: 0.6rem; margin-top: 2rem; padding: 0.95rem 1.1rem;
  border: 1px solid var(--line); border-radius: 10px; background: var(--paper-bright);
  font-family: var(--sans); font-size: 0.88rem; color: var(--muted);
}}
.hub-next a {{
  color: var(--ink); font-weight: 600; text-decoration-color: var(--sun);
}}
.hub-crosspicks {{
  border: 1px solid var(--line); border-left: 3px solid var(--sun);
  border-radius: 10px; background: var(--paper-bright);
  padding: 1.15rem 1.2rem; margin: 2rem 0 0;
  font-family: var(--sans); font-size: 0.88rem; line-height: 1.55; color: var(--ink-soft);
}}
.hub-crosspicks p {{ margin: 0 0 0.7rem; }}
.hub-crosspicks p:last-child {{ margin-bottom: 0; }}
.hub-crosspicks strong {{ color: var(--ink); }}
.hub-crosspicks a {{ color: var(--ink); text-decoration-color: var(--line); }}
.hub-crosspicks a:hover {{ text-decoration-color: var(--sun); }}
.hub-cross-foot {{
  padding-top: 0.65rem; border-top: 1px solid var(--line);
  font-size: 0.83rem; color: var(--muted);
}}
@media (max-width: 620px) {{
  .hub-clash {{ grid-template-columns: 1fr; }}
  .hub-question {{ font-size: 1.28rem; }}
  .hub-panel h2 {{ font-size: 1.48rem; }}
  .hub-tab {{ padding: 0.55rem 0.7rem; font-size: 0.83rem; }}
}}
</style>
<article class="issue-hub">
<section class="hub-hero">
  <p class="kicker">Issue {issue} · {dateline}</p>
  <div class="hub-question-box">
    <p class="hub-eyebrow">The Originating Question</p>
    <h1 class="hub-question">&ldquo;{html.escape(question)}&rdquo;</h1>
  </div>
  <p class="hub-sub">One question, two independent essays, plus my unedited raw notes, the verbatim AI conversation, and published claim audits.</p>
</section>

<section class="hub-clash" aria-label="Two essays compared">
  <div class="hub-side hub-side-author">
    <p class="hub-eyebrow">Author&rsquo;s Essay · Human-Directed</p>
    <h2>{html.escape(author_entry['title'])}</h2>
    <p class="hub-side-dek">{html.escape(author_entry['dek'])}</p>
    <p class="hub-side-links"><a class="hub-jump" href="#author" data-switch="author">Read essay &darr;</a>{a_audio_link} · <a href="{author_audit}">Audit &#x2197;</a></p>
  </div>
  <div class="hub-side hub-side-machine">
    <p class="hub-eyebrow">Machine&rsquo;s Essay · AI-Only</p>
    <h2>{html.escape(machine_entry['title'])}</h2>
    <p class="hub-side-dek">{html.escape(machine_entry['dek'])}</p>
    <p class="hub-side-links"><a class="hub-jump" href="#machine" data-switch="machine">Read essay &darr;</a>{m_audio_link} · <a href="{machine_audit}">Audit &#x2197;</a></p>
  </div>
</section>{collision_html}

<section class="hub-proof" aria-label="Human origin and provenance">
  <p class="hub-eyebrow">Where This Started · Author&rsquo;s Raw Notes (No AI)</p>
  <blockquote class="hub-quote">&ldquo;{html.escape(hub['raw_notes_excerpt'])}&rdquo;</blockquote>
  <div class="hub-pills">
    {raw_jump_link}
    <a class="hub-pill" href="{edr_href}">Verbatim AI conversation &amp; runner-up drafts (EDR) &#x2197;</a>
    <a class="hub-pill" href="{author_audit}">Author audit &#x2197;</a>
    <a class="hub-pill" href="{machine_audit}">Machine audit &#x2197;</a>
  </div>
</section>

<div class="hub-reader" id="reader">
  <div class="hub-tabs" role="tablist" aria-label="Issue {issue} reading view">
    <button type="button" class="hub-tab" role="tab" id="tab-author" aria-controls="panel-author" aria-selected="true" data-tab="author">Author&rsquo;s Essay</button>
    <button type="button" class="hub-tab" role="tab" id="tab-machine" aria-controls="panel-machine" aria-selected="false" data-tab="machine">Machine&rsquo;s Essay</button>
    {raw_tab_btn}
  </div>

  <section class="hub-panel is-active" id="panel-author" role="tabpanel" aria-labelledby="tab-author" data-panel="author">
    <p class="hub-panel-role">Author&rsquo;s Essay · Built with AI from Author&rsquo;s Raw Notes</p>
    <h2>{html.escape(author_entry['title'])}</h2>
    {author_entry['dek_html']}
    <p class="hub-panel-meta"><a href="../../p/{author_entry['slug']}/">Standalone page</a>{a_audio_link} · <a href="{author_audit}">The audit &#x2197;</a></p>
    <div class="hub-body">
{author_entry['body']}
    </div>
    <div class="hub-next">
      <span>Next in Issue {issue}:</span>
      <a href="#machine" data-switch="machine">Read Machine&rsquo;s Essay ({html.escape(machine_entry['title'])}) &rarr;</a>
    </div>
  </section>

  <section class="hub-panel" id="panel-machine" role="tabpanel" aria-labelledby="tab-machine" data-panel="machine">
    <p class="hub-panel-role">Machine&rsquo;s Essay · AI-Only (Zero Human Input Beyond the Question)</p>
    <h2>{html.escape(machine_entry['title'])}</h2>
    {machine_entry['dek_html']}
    <p class="hub-panel-meta"><a href="../../p/{machine_entry['slug']}/">Standalone page</a>{m_audio_link} · <a href="{machine_audit}">The audit &#x2197;</a></p>
    {origin_block}
    <div class="hub-body">
{machine_entry['body']}
    </div>
    <div class="hub-next">
      <span>Compare with where this started:</span>
      {next_after_machine}
    </div>
  </section>

  {raw_panel_html}
</div>

{cross_html}
</article>
<script>
(function() {{
  document.documentElement.classList.add('js-ready');
  var tabs = document.querySelectorAll('.hub-tab[data-tab]');
  var panels = document.querySelectorAll('.hub-panel[data-panel]');
  var valid = {{}};
  tabs.forEach(function(t) {{ valid[t.getAttribute('data-tab')] = true; }});
  function activate(name, scrollToReader) {{
    if (!valid[name]) name = 'author';
    tabs.forEach(function(t) {{
      var on = t.getAttribute('data-tab') === name;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
    }});
    panels.forEach(function(p) {{
      p.classList.toggle('is-active', p.getAttribute('data-panel') === name);
    }});
    if (history.replaceState) {{
      history.replaceState(null, '', '#' + name);
    }}
    if (scrollToReader) {{
      var reader = document.getElementById('reader');
      if (reader) reader.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
    }}
  }}
  tabs.forEach(function(t) {{
    t.addEventListener('click', function() {{ activate(t.getAttribute('data-tab'), false); }});
  }});
  document.querySelectorAll('[data-switch]').forEach(function(el) {{
    el.addEventListener('click', function(e) {{
      e.preventDefault();
      activate(el.getAttribute('data-switch'), true);
    }});
  }});
  var initial = (location.hash || '').replace(/^#/, '');
  activate(valid[initial] ? initial : 'author', false);
  window.addEventListener('hashchange', function() {{
    var h = (location.hash || '').replace(/^#/, '');
    if (valid[h]) activate(h, false);
  }});
}})();
</script>"""
    desc = (
        f"Issue {issue}: {author_entry['title']} (human-authored) vs. {machine_entry['title']} "
        f"(machine-only), plus the author's raw notes and full development record."
    )
    return render(
        f"Issue {issue}: {author_entry['title']}",
        desc,
        "../../",
        main,
        f"/issues/{issue}/",
        ogtype="article",
    )


def render_home_main(essays, teaser, side_by_issue=None):
    """Homepage body: hero, latest essay, Daily State teaser, recent essays."""
    latest = essays[0]
    latest_card = render_latest_card(latest, side_by_issue)
    recent = "\n".join(
        f"<p class=\"row\"><a href=\"p/{e['slug']}/\">{html.escape(e['title'])}</a> "
        f"<span class=\"meta\">Issue {e['issue']}</span></p>"
        for e in essays[1:6]
    )
    teaser_block = f"{teaser}\n" if teaser else ""
    return f"""<section class="hero hero-centered">
{OBSERVATORY}
<h1>Signal &amp; Noise</h1>
<div class="gold-rule"></div>
<p class="tagline">Same subject. Two kinds of intelligence.</p>
<p class="hero-intro">Essays exploring the interplay between AI, judgment, and human consequences. Each issue starts with one question and produces two essays: <strong>the human-authored essay</strong>, built with AI from my raw draft, and <strong>the machine-only essay</strong>, written and edited by AI with no human input. Both are checked by AI, with discovered errors published in the <a href="https://github.com/scipher888/signal-noise-audit-snapshot">audit</a>.</p>
</section>
{latest_card}
{teaser_block}<section class="recent">
<h2>Recent</h2>
{recent}
<p><a href="archive/">Full archive →</a></p>
</section>"""


def render_home(essays, teaser, side_by_issue=None):
    """Full homepage HTML. `teaser` is the Daily State card from daily_state.render_home_teaser()."""
    page = render("Signal & Noise", HOME_DESC, "", render_home_main(essays, teaser, side_by_issue), "/")
    return page.replace(
        "<title>Signal &amp; Noise — Signal &amp; Noise</title>",
        "<title>Signal &amp; Noise</title>",
    )


def build():
    entries = []
    for slug, (issue, rel, date, precision) in MANIFEST.items():
        path = resolve_source(rel)
        if path:
            title, dek_html, body = load_source(path, slug)
            if slug in CHROME_STRIPS:
                matches = re.findall(CHROME_STRIPS[slug], body, re.S)
                assert len(matches) == 1, f"chrome strip must match exactly once in {slug}, got {len(matches)}"
                body = re.sub(CHROME_STRIPS[slug], "", body, flags=re.S).strip()
        else:
            title, dek_html, body = recover_from_built(slug)
        entries.append(dict(slug=slug, issue=issue, title=title, dek=re.sub(r"<[^>]+>", "", dek_html).strip(),
                            dek_html=dek_html, body=body, date=date, precision=precision, src=rel))
        d = os.path.join(OUT, "p", slug)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
            essay_page(slug, issue, title, dek_html, body, date, precision))

    side_entries = []
    for slug, (issue, role, rel, date, precision) in SIDE_PAGES.items():
        path = resolve_source(rel)
        if not path:
            raise SystemExit(f"missing source for {slug}: {rel}")
        title, dek_html, body = load_source(path, slug)
        side_entries.append(dict(slug=slug, issue=issue, title=title,
                                 dek=re.sub(r"<[^>]+>", "", dek_html).strip(),
                                 dek_html=dek_html, body=body, date=date,
                                 precision=precision, src=rel, role=role))
        d = os.path.join(OUT, "p", slug)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
            essay_page(slug, issue, title, dek_html, body, date, precision, here=role))

    essays = sorted([e for e in entries if e["issue"]], key=lambda e: e["issue"], reverse=True)
    companions = [e for e in entries if not e["issue"]]

    side_by_issue = {}
    for se in side_entries:
        side_by_issue.setdefault(se["issue"], {})[se["role"]] = se
    author_by_issue = {e["issue"]: e for e in essays}

    # unified issue hubs (/issues/<N>/)
    for hub_issue in sorted(ISSUE_HUBS):
        a_entry = author_by_issue.get(hub_issue)
        m_entry = side_by_issue.get(hub_issue, {}).get("machine")
        r_entry = side_by_issue.get(hub_issue, {}).get("unaided")
        if a_entry and m_entry:
            hub_dir = os.path.join(OUT, "issues", str(hub_issue))
            os.makedirs(hub_dir, exist_ok=True)
            open(os.path.join(hub_dir, "index.html"), "w", encoding="utf-8").write(
                render_issue_hub(hub_issue, a_entry, m_entry, r_entry)
            )

    # archive
    rows = []
    for e in essays:
        hub_note = (
            f' · <a href="../issues/{e["issue"]}/">Issue hub</a>'
            if e["issue"] in ISSUE_HUBS
            else ""
        )
        rows.append(f"<p class=\"row\"><a href=\"../p/{e['slug']}/\">{html.escape(e['title'])}</a> "
                    f"<span class=\"meta\">Issue {e['issue']} · {display_date(e['date'], e['precision'])}{hub_note}</span>"
                    + (f"<span class=\"line\">{html.escape(e['dek'])}</span>" if e["dek"] else "") + "</p>")
    comp_rows = [f"<p class=\"row\"><a href=\"../p/{e['slug']}/\">{html.escape(e['title'])}</a> "
                 f"<span class=\"meta\">Process note</span></p>" for e in companions if e["slug"] not in UNLISTED_SLUGS]
    archive_main = ("<h1>Archive</h1>\n<p class=\"intro\">Every issue, newest first. Each piece links its published "
                    "audit in The World Behind the Words.</p>\n" + "\n".join(rows)
                    + "\n<h2>Process notes</h2>\n" + "\n".join(comp_rows))
    os.makedirs(os.path.join(OUT, "archive"), exist_ok=True)
    open(os.path.join(OUT, "archive", "index.html"), "w", encoding="utf-8").write(
        render("Archive", "Every Signal & Noise issue, newest first.", "../", archive_main, "/archive/"))

    # home — Daily State teaser is shared with daily_state.py so the two cannot drift.
    import daily_state
    teaser = daily_state.render_home_teaser_from_repo(OUT)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(
        render_home(essays, teaser, side_by_issue))

    # about
    about_main = """<article>
<h1>About</h1>
<p><strong>Signal &amp; Noise</strong> is for people who like to think about the interplay between AI, judgment, and human consequences.</p>
<p><strong>Daily State of AI</strong> is for people who enjoy keeping up with AI and exploring AI-discovered angles that may not be in the news or on social media yet.</p>
<h2>Who Writes This</h2>
<p>I'm Synthia Cipher.</p>
<p>This is a transparent public record of learning how to create things with AI. I am a novice with aspirations to be a dilettante.</p>
<p>I use a pen name because my day-job industry understandably takes a dim view of people who, on purpose or by accident, wade into controversial issues on social media and create PR liabilities for the institution.</p>
<p>I use AI workflows to research, draft, and pressure-test the work. The final say, editorial judgment, published claims, and any errors are mine.</p>
<h2>Signal &amp; Noise</h2>
<p>One of the most fascinating parts of building with AI is seeing the difference between how AI (already superhuman in some domains and arguably approaching AGI) "thinks" and how humans (in this case, me) think.</p>
<p>To explore this, each Signal &amp; Noise issue starts with a question that I answer with a raw brain sweep, a stream-of-consciousness first draft. One workflow uses four frontier AI models to turn that raw draft into the human-authored essay. In parallel, another workflow sends the exact same question to the same four models to draft machine-only essays, and a separate AI picks the winner and handles edits with no human input.</p>
<p>It's surprising (though maybe it shouldn't be, given that AI is trained on human thought) how much overlap there often is in the claims. The real difference usually comes down to lived experience, desires, and goals: an individual human perspective that is mostly absent from the machine essays.</p>
<p>Same subject. Two kinds of intelligence.</p>
<p>For transparency, each essay is checked by AI and the discovered errors are published in the <a href="https://github.com/scipher888/signal-noise-audit-snapshot">audit</a>, which may itself contain errors.</p>
<h2>Daily State of AI</h2>
<p>The workflow scans AI-related X feeds, looks for insights that aren't already being discussed, and builds a daily report, audio episode, short, and occasional cartoon around them. The goal is to stay grounded in where the AI conversation is today while surfacing a genuinely fresh angle that AI discovers in the day's material.</p>
<blockquote>
<p>My hope is that others can learn to orchestrate this intelligence to improve their own lives in new and yet-to-be-discovered ways.</p>
</blockquote>
<h2>Process Transparency</h2>
<p>Public audit trail: <a href="https://github.com/scipher888/signal-noise-audit-snapshot">Editorial Audit Snapshot</a>.</p>
<p>How I approach X and other public platforms: <a href="../social/">Social Media Notes</a>.</p>
<h2>Follow</h2>
<p>Free. New issues on <a href="../subscribe/">X, Bluesky, or by RSS</a>.</p>
</article>"""
    os.makedirs(os.path.join(OUT, "about"), exist_ok=True)
    open(os.path.join(OUT, "about", "index.html"), "w", encoding="utf-8").write(
        render("About", "Signal & Noise and Daily State of AI: human-vs-AI essays, published audits, and AI-discovered angles by Synthia Cipher.", "../", about_main, "/about/"))

    # social — public transparency note on how Synthia Cipher uses social media
    social_main = """<article>
<h1>Social Media Notes</h1>
<p class="dek"><em>How I use X and other public platforms alongside Signal &amp; Noise.</em></p>
<p>Because Signal &amp; Noise is a public record of learning to think and build with AI, it makes sense to be just as transparent about how I show up on social media.</p>
<h2>The Thinking Gym</h2>
<p>I treat social media less like a broadcast megaphone and more like a thinking gym: a place to read sharp people closely, test half-formed reactions against disagreement, and sharpen my own judgment. Good conversations are the point, whether or not an algorithm rewards them.</p>
<h2>Human-Posted, AI-Assisted</h2>
<ul>
  <li><strong>No auto-posting bots.</strong> Every post and reply from <a href="https://x.com/signalnoisepub">@signalnoisepub</a> is reviewed, edited, and posted manually by me.</li>
  <li><strong>AI as a sparring partner.</strong> Just as I use AI workflows to draft and pressure-test essays, I sometimes use AI to spar over a reply angle, cut fluff, or check whether I am stating a mechanism or fact the conversation has not established.</li>
  <li><strong>I own every claim.</strong> If I cannot defend a sentence when someone pushes back, I do not post it.</li>
</ul>
<h2>Rules of the Road</h2>
<ul>
  <li><strong>Criticize ideas, not people.</strong> Stay respectful, skip dunk piles, and avoid manufactured outrage.</li>
  <li><strong>Show the work natively.</strong> When I share a Signal &amp; Noise issue, I aim to put the sharpest divergence between my essay and the machine's essay directly in the post rather than posting a bare newsletter ad.</li>
  <li><strong>Prefer concrete over abstract.</strong> Real experiments, workflow results, and published claim audits beat generic aphorisms.</li>
  <li><strong>Silence beats filler.</strong> If I have nothing genuine to add to a conversation, I skip it.</li>
</ul>
<h2>Where to Find Me</h2>
<p>Primary public accounts: <a href="https://x.com/signalnoisepub">@signalnoisepub on X</a> and <a href="https://bsky.app/profile/synthiacipher.bsky.social">@synthiacipher.bsky.social on Bluesky</a>. I also occasionally read and participate on Hacker News, and you can always follow new issues directly on <a href="../subscribe/">Signal &amp; Noise</a>.</p>
</article>"""
    os.makedirs(os.path.join(OUT, "social"), exist_ok=True)
    open(os.path.join(OUT, "social", "index.html"), "w", encoding="utf-8").write(
        render("Social Media Notes", "How Synthia Cipher uses X and other public platforms: manual posting, AI sparring, and public rules of the road.", "../", social_main, "/social/"))

    # synthia — custom-domain author hub page (Twilight palette, matching scipher888.github.io/synthia-cipher/)
    synthia_desc = "Signal & Noise by Synthia Cipher: my argument vs. an AI's on the same hard question, with published claim audits. Pen name; AI workflows assist, I decide and own every claim."
    synthia_url = f"{BASE_URL}/synthia/"
    synthia_ogimage = preview_image_url()
    synthia_html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Synthia Cipher — Signal &amp; Noise</title>
  <meta name="description" content="{html.escape(synthia_desc)}">
  <link rel="canonical" href="{synthia_url}">
  <link rel="icon" href="../assets/cipher-glyph.svg">
  <link rel="alternate" type="application/rss+xml" title="Signal &amp; Noise" href="../feed.xml">
  <meta property="og:site_name" content="Signal &amp; Noise">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Synthia Cipher">
  <meta property="og:description" content="{html.escape(synthia_desc)}">
  <meta property="og:url" content="{synthia_url}">
  <meta property="og:image" content="{synthia_ogimage}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="Synthia Cipher">
  <meta name="twitter:description" content="{html.escape(synthia_desc)}">
  <meta name="twitter:image" content="{synthia_ogimage}">
  <style>
    :root {{
      --aubergine: #211827;
      --iris: #7664a6;
      --copper: #c47855;
      --bone: #f4efe6;
      --paper: #faf7f2;
      --ink: #211827;
      --muted: #6b6275;
      --rule: #e3ddd6;
      --font-serif: "Iowan Old Style", Palatino, Georgia, serif;
      --font-sans: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, sans-serif;
    }}
    * {{ box-sizing: border-box; }}
    html {{ background: var(--paper); }}
    body {{
      margin: 0 auto;
      max-width: 960px;
      padding: 0 1.5rem;
      color: var(--ink);
      background: var(--paper);
      font-family: var(--font-sans);
      font-size: 17px;
      line-height: 1.6;
    }}
    a {{ color: var(--ink); }}
    .glyph {{
      display: inline-block;
      width: 24px;
      height: 24px;
      background: center / contain no-repeat url("../assets/cipher-glyph.svg");
      vertical-align: -5px;
    }}
    .glyph.small {{ width: 16px; height: 16px; vertical-align: -2px; }}
    .nav {{
      display: flex; align-items: center; justify-content: space-between;
      flex-wrap: wrap; gap: 1rem; padding: 1.6rem 0; border-bottom: 1px solid var(--rule);
    }}
    .brand {{ display: inline-flex; align-items: center; gap: 10px; text-decoration: none; }}
    .brand-name {{ font-family: var(--font-serif); font-size: 1.3rem; color: var(--aubergine); }}
    .nav-links {{ display: flex; flex-wrap: wrap; gap: 0.35rem 1.2rem; }}
    .nav-links a {{ font-size: 0.95rem; color: var(--muted); text-decoration: none; }}
    .nav-links a:hover {{ color: var(--copper); }}
    .hero {{
      display: flex; gap: 2.4rem; align-items: center; flex-wrap: wrap;
      background: var(--aubergine); color: var(--bone);
      border-radius: 14px; padding: 2.4rem; margin: 2.2rem 0;
    }}
    .portrait-wrap {{ flex: 0 0 200px; }}
    .portrait {{
      width: 200px; height: 200px; object-fit: cover; border-radius: 12px;
      display: block; background: #2c2030;
    }}
    .hero-text {{ flex: 1; min-width: 300px; }}
    .hero-text h1 {{ font-family: var(--font-serif); font-size: 2.6rem; margin: 0 0 0.3rem; color: var(--bone); }}
    .tagline {{ font-style: italic; color: #c4b6e0; font-size: 1.2rem; line-height: 1.3; margin: 0 0 1rem; }}
    .intro {{ font-size: 1.05rem; color: #e8ddec; margin: 0 0 1rem; max-width: 46ch; }}
    .intro p {{ margin: 0 0 1em; }}
    .intro p:last-child {{ margin-bottom: 0; }}
    .portrait-note {{ font-size: 0.82rem; color: #b3a3bd; margin: 0; }}
    @media (max-width: 720px) {{
      .hero {{ padding: 1.6rem; }}
      .hero-text h1 {{ font-size: 2.15rem; }}
      .tagline {{ font-size: 1.08rem; }}
    }}
    .cards {{ display: flex; flex-direction: column; gap: 1.1rem; margin: 0 0 2.4rem; }}
    .card {{
      border: 1px solid var(--rule); border-radius: 12px;
      padding: 1.6rem 1.5rem; text-decoration: none; color: var(--ink);
      background: #fff; display: flex; flex-direction: column; gap: 0.6rem;
    }}
    .card:hover {{ border-color: var(--copper); }}
    .card-eyebrow {{ font-family: var(--font-serif); font-size: 1.25rem; color: var(--aubergine); }}
    .card-line {{ margin: 0; color: var(--muted); font-size: 0.98rem; max-width: 62ch; }}
    .card-go {{ color: var(--copper); font-size: 0.92rem; margin-top: auto; }}
    .card-primary {{ border-width: 2px; border-color: var(--iris); }}
    .card-primary:hover {{ border-color: var(--copper); }}
    .card-archive {{ background: transparent; padding: 1.1rem 1.5rem; }}
    .card-archive .card-eyebrow {{ font-size: 1.05rem; }}
    .card-archive .card-line {{ font-size: 0.92rem; }}
    .card-archive .card-go {{ font-size: 0.88rem; }}
    .card-flag {{
      font-family: var(--font-sans); font-size: 0.72rem; letter-spacing: 0.06em;
      text-transform: uppercase; color: var(--muted); border: 1px solid var(--rule);
      border-radius: 999px; padding: 0.15rem 0.55rem; vertical-align: 2px; margin-left: 0.4rem;
    }}
    .about {{ border-top: 1px solid var(--rule); padding-top: 1.8rem; margin-bottom: 2.4rem; max-width: 62ch; }}
    .about h2 {{ font-family: var(--font-serif); font-size: 1.4rem; color: var(--aubergine); margin: 0 0 0.8rem; }}
    .about p {{ color: #3a3340; margin: 0 0 1rem; }}
    .foot {{
      display: flex; justify-content: space-between; flex-wrap: wrap; gap: 0.8rem;
      align-items: center; border-top: 1px solid var(--rule);
      padding: 1.4rem 0 3rem; color: var(--muted); font-size: 0.85rem;
    }}
    .foot a {{ color: var(--muted); text-decoration: none; }}
    .foot a:hover {{ color: var(--copper); }}
  </style>
</head>
<body>

<header class="nav">
  <a class="brand" href="./">
    <span class="glyph" aria-hidden="true"></span>
    <span class="brand-name">Synthia Cipher</span>
  </a>
  <nav class="nav-links">
    <a href="../">Signal &amp; Noise</a>
    <a href="../projects/">Projects</a>
    <a href="../about/">About</a>
    <a href="../subscribe/">Follow</a>
  </nav>
</header>

<section class="hero">
  <div class="portrait-wrap">
    <img class="portrait" src="../assets/synthia-portrait.png" alt="An illustrated author portrait for the pen name Synthia Cipher">
  </div>
  <div class="hero-text">
    <h1>Synthia Cipher</h1>
    <p class="tagline">One hard question. Two arguments: mine and an AI's.</p>
    <div class="intro">
      <p>I publish Signal&nbsp;&amp;&nbsp;Noise under a pen name: paired essays putting my argument side by side with a machine-only argument on the same question, plus published claim audits.</p>
      <p>I use AI workflows to research, draft, and pressure-test the work. The editorial judgment, published claims, and any errors are mine.</p>
    </div>
    <p class="portrait-note">A hand-drawn, AI-colored portrait depicting the pen name rather than a physical likeness.</p>
  </div>
</section>

<section class="cards">
  <a class="card card-primary" href="../">
    <span class="card-eyebrow">Signal &amp; Noise</span>
    <p class="card-line">One hard question, two essays — mine and an AI's — side by side. Both are checked and the discovered errors are published in open claim audits.</p>
    <span class="card-go">Read Signal &amp; Noise →</span>
  </a>
  <a class="card" href="../daily-state/">
    <span class="card-eyebrow">Daily State of AI</span>
    <p class="card-line">A few minutes each morning on what changed in AI and why it matters. Video shorts, a written edition, Spotify audio, and executable claim audits. Made with AI from public sources, then checked.</p>
    <span class="card-go">Open Daily State of AI →</span>
  </a>
  <a class="card card-archive" href="https://scipher888.github.io/intuition/">
    <span class="card-eyebrow">Intuition <span class="card-flag">complete</span></span>
    <p class="card-line">Where an idea could stay early, personal, and in motion — the version I wanted to be true, set down first. Four issues, 2026, staying as written.</p>
    <span class="card-go">Browse the archive →</span>
  </a>
</section>

<section class="about" id="about">
  <h2>About</h2>
  <p>Synthia Cipher is a pen name, used for professional privacy. There used to be two publications: Signal &amp; Noise was the rigorous side; Intuition was the early side — hunches and arguments still forming. In August 2026 that became one place. Every Signal &amp; Noise topic now ships as two essays — mine, and the AI's — with published audits of what checking found. Intuition closed, complete — its four issues stay as written.</p>
  <p>I use AI tools to draft and pressure-test the work. The editorial judgment, final wording, published claims, and any errors are mine. <a href="../about/">Read the full About page →</a></p>
</section>

<footer class="foot">
  <span class="foot-sig"><span class="glyph small" aria-hidden="true"></span> by Synthia Cipher</span>
  <span class="foot-links"><a href="../">Signal &amp; Noise</a> · <a href="../projects/">Projects</a> · <a href="../subscribe/">Follow</a> · <a href="https://scipher888.github.io/intuition/">Intuition (archive)</a> · <a href="https://scipher888.github.io/signal-noise-audit-snapshot/world/">The World Behind the Words</a></span>
</footer>

<script data-goatcounter="https://synthiacipher.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
"""
    os.makedirs(os.path.join(OUT, "synthia"), exist_ok=True)
    open(os.path.join(OUT, "synthia", "index.html"), "w", encoding="utf-8").write(synthia_html)

    # projects — curated showcase of AI-orchestrated builds outside Signal & Noise essays.
    # Add new public projects here to have them appear automatically on /projects/.
    projects_active = [
        {
            "name": "Daily State of AI",
            "tag": "Daily Briefing",
            "accent": "ai",
            "href": "../daily-state/",
            "external": False,
            "summary": "Morning AI intelligence briefing built from live discourse: a fresh AI-discovered angle, written report, Spotify audio, vertical shorts, and an independent claim audit.",
            "cta": "Open Daily State of AI →",
        },
        {
            "name": "Daily State of LA Sports",
            "tag": "Daily Briefing",
            "accent": "sports",
            "href": "https://scipher888.github.io/daily-state-la-sports-web/",
            "external": True,
            "summary": "Plain-English daily sports briefing for non-fans covering eight LA & SoCal teams (Lakers, Clippers, Rams, Chargers, Kings, Ducks, USC, UCLA) with Eve audio, vertical shorts, and editorial cartoons.",
            "cta": "Open Daily State of LA Sports ↗",
        },
        {
            "name": "Left To Solve",
            "tag": "Formal Math",
            "accent": "math",
            "href": "https://lefttosolve.com/a/scipher888",
            "external": True,
            "summary": "AI-assisted Lean 4 theorem formalization — contributing machine-verified proofs and reduction steps for open mathematical problems to open-math-agents.",
            "cta": "View scipher888 on Left To Solve ↗",
        },
        {
            "name": "Code-Based Videos",
            "tag": "Video Essays",
            "accent": "videos",
            "href": "videos/",
            "external": False,
            "summary": "Short video essays and interactive visual studios on Gödel–Escher–Bach, biomechanics, philosophy, psychology, and speculative worlds — built end-to-end in code with Remotion procedural visuals, algorithmic Python scores, and Eve narration.",
            "cta": "Browse Code-Based Videos →",
        },
    ]
    projects_archive = [
        {
            "name": "Intuition",
            "tag": "Archive · Complete",
            "accent": "archive",
            "href": "https://scipher888.github.io/intuition/",
            "external": True,
            "summary": "Where an idea could stay early, personal, and in motion before Signal & Noise merged both sides into one paired format. Four issues from 2026, kept as written.",
            "cta": "Browse Intuition Archive ↗",
        },
    ]

    def _render_project_cards(items):
        cards = []
        for item in items:
            ext = ' target="_blank" rel="noopener"' if item["external"] else ""
            cards.append(
                f'  <a class="project-card project-{item["accent"]}" href="{html.escape(item["href"], quote=True)}"{ext}>\n'
                f'    <div class="project-top">\n'
                f'      <span class="project-name">{html.escape(item["name"])}</span>\n'
                f'      <span class="project-tag">{html.escape(item["tag"])}</span>\n'
                f'    </div>\n'
                f'    <p class="project-desc">{html.escape(item["summary"])}</p>\n'
                f'    <span class="project-cta">{html.escape(item["cta"])}</span>\n'
                f'  </a>'
            )
        return '<div class="projects-grid">\n' + "\n".join(cards) + "\n</div>"

    projects_main = (
        "<h1>Projects</h1>\n"
        "<p class=\"intro\">Other experiments, daily briefings, and AI-orchestrated builds — kept separate from "
        "<a href=\"../\">Signal &amp; Noise</a> essays so each project can keep its own format, schedule, and visual identity.</p>\n"
        "<h2 class=\"projects-section-title\">Active</h2>\n"
        f"{_render_project_cards(projects_active)}\n"
        "<h2 class=\"projects-section-title\">Archive</h2>\n"
        f"{_render_project_cards(projects_archive)}\n"
    )
    os.makedirs(os.path.join(OUT, "projects"), exist_ok=True)
    open(os.path.join(OUT, "projects", "index.html"), "w", encoding="utf-8").write(
        render("Projects", "Daily State of AI, Daily State of LA Sports, Left To Solve, Code-Based Videos, and other AI-orchestrated projects by Synthia Cipher.", "../", projects_main, "/projects/"))

    # projects/videos — gallery hub for deterministic code-rendered video essays.
    # Add new video essays here (newest first) and build their screening room below.
    video_essays = [
        {
            "slug": "geb",
            "accent": "geb",
            "kicker": "Head-to-Head Benchmark · Gemini Build · After Douglas R. Hofstadter",
            "title": "The Eternal Golden Braid: Gödel, Escher, Bach & Strange Loops",
            "href": "../geb/",
            "poster": "../geb/media/poster-16x9.jpg",
            "poster_alt": "Procedural three-strand luminous Eternal Golden Braid diagram uniting Kurt Gödel, M. C. Escher, and Johann Sebastian Bach",
            "badge": "6m 21s · 16:9 + 5 Labs · Gemini",
            "summary": "How does mindless, rule-following matter ever wake up and say 'I'? Built in Remotion with a real whole-tone rising canon and simultaneous forward/retrograde Crab Canon (xAI eve narration), paired with five playable browser labs. Compare directly with GPT-6.3 Astra's single-shot take right next to it.",
            "cta": "Watch & Explore Gemini's Build →",
        },
        {
            "slug": "geb-astra",
            "accent": "biceps",
            "kicker": "Head-to-Head Benchmark · GPT-6.3 Astra (Max Reasoning) · Single-Shot",
            "title": "Strange Loops: Gödel, Escher, Bach — An Interactive Field Guide & Essay",
            "href": "../geb-astra/",
            "poster": "../geb-astra/media/poster-16x9.jpg",
            "poster_alt": "GPT-6.3 Astra procedural trefoil braid and editorial typography title frame for Gödel, Escher, Bach",
            "badge": "6m 22s · 16:9 + 6 Labs · GPT-6.3 Astra",
            "summary": "The exact same minimal Gödel, Escher, Bach brief handed single-shot to OpenAI's GPT-6.3 Astra (max reasoning via OpenRouter, $10.12 total spend). Astra independently chose Node @napi-rs/canvas, xAI lux narration with word timestamps, procedural Python music, embedded subtitles, and six museum-grade interactive experiments.",
            "cta": "Watch & Explore GPT-6.3 Astra's Build →",
        },
        {
            "slug": "biceps",
            "accent": "biceps",
            "kicker": "After Dr. Rishi Garg et al. · Orthopedic Biomechanics",
            "title": "The Over-the-Dome Pulley: Role of the Biceps Tendon as a Humeral Head Depressor",
            "href": "../biceps/",
            "poster": "../biceps/media/poster-16x9.jpg",
            "poster_alt": "Procedural surgical-blueprint vector proof showing capstan pulley depression and concavity compression of the long head of the biceps tendon",
            "badge": "4m 50s · 16:9",
            "summary": "Why does an elbow muscle anchor inside the shoulder joint? Grounded in Chapter 5 of The Management of Biceps Pathology (Springer, 2021) by Dr. Rishi Garg and colleagues, this visual physics essay unpacks capstan pulley vectors, the long-head vs. short-head paradox, rotator cuff compensation, and arthroscopic biceps rerouting.",
            "cta": "Watch The Over-the-Dome Pulley →",
        },
        {
            "slug": "culture",
            "accent": "culture",
            "kicker": "After Iain M. Banks · Science Fiction & AI Ethics",
            "title": "The Culture: Benevolent Gods, Impossible Worlds, and Choosing The Real",
            "href": "../culture/",
            "poster": "../culture/media/poster-16x9.jpg",
            "poster_alt": "Procedural cutaway diagram of the 14-layer Shellworld Sursamen from The Culture video essay",
            "badge": "5m 05s · 16:9 + 9:16",
            "summary": "What if superintelligent machines took over — and were kinder, wittier, and more ethical than we ever managed to be? Six philosophical ideas across Iain M. Banks's Culture novels, from Orbital rings and 11-microsecond battles to why fragile minds still choose The Real.",
            "cta": "Watch The Culture →",
        },
        {
            "slug": "hollis",
            "accent": "hollis",
            "kicker": "After James Hollis · Depth Psychology",
            "title": "Relocating Your Center of Gravity",
            "href": "../hollis/",
            "poster": "../hollis/media/poster-16x9.jpg",
            "poster_alt": "Procedural amber-gold inner compass diagram from the James Hollis video essay",
            "badge": "4m 11s · 16:9 + 9:16",
            "summary": "Stop blaming your parents, your partner, or the culture for your stagnation. Six bedrock ideas distilled across Jungian analyst James Hollis's books on the provisional personality, the Middle Passage, and authoring your own life.",
            "cta": "Watch Relocating Your Center of Gravity →",
        },
    ]

    video_cards = []
    for v in video_essays:
        video_cards.append(
            f'  <a class="video-card video-{v["accent"]}" href="{html.escape(v["href"], quote=True)}">\n'
            f'    <div class="video-card-media">\n'
            f'      <img src="{html.escape(v["poster"], quote=True)}" alt="{html.escape(v["poster_alt"], quote=True)}" loading="lazy">\n'
            f'      <span class="video-card-badge">{html.escape(v["badge"])}</span>\n'
            f'    </div>\n'
            f'    <div class="video-card-body">\n'
            f'      <p class="video-card-kicker">{html.escape(v["kicker"])}</p>\n'
            f'      <h2 class="video-card-title">{html.escape(v["title"])}</h2>\n'
            f'      <p class="video-card-desc">{html.escape(v["summary"])}</p>\n'
            f'      <span class="video-card-cta">{html.escape(v["cta"])}</span>\n'
            f'    </div>\n'
            f'  </a>'
        )

    videos_main = (
        '<p class="hollis-back"><a href="../">← All Projects</a></p>\n'
        '<p class="kicker">Screening Room · Procedural Cinema</p>\n'
        '<h1>Code-Based Videos</h1>\n'
        '<p class="dek">Video essays rendered deterministically as code artifacts — procedural SVG and Canvas motion geometry, algorithmic Python scores, and neural narration, with zero stock footage. Now featuring our first frontier-model head-to-head: <strong>Gemini vs. GPT-6.3 Astra</strong> on the same <em>Gödel, Escher, Bach</em> brief.</p>\n'
        '<div class="video-gallery">\n' + "\n".join(video_cards) + '\n</div>\n'
    )
    os.makedirs(os.path.join(OUT, "projects", "videos"), exist_ok=True)
    open(os.path.join(OUT, "projects", "videos", "index.html"), "w", encoding="utf-8").write(
        render(
            "Code-Based Videos",
            "Code-rendered video essays on Gödel–Escher–Bach, orthopedic biomechanics, Iain M. Banks's Culture series, James Hollis, and more — built with Remotion procedural geometry, algorithmic Python scores, and Eve narration.",
            "../../",
            videos_main,
            "/projects/videos/",
            ogimage=f"{BASE_URL}/projects/geb/media/poster-16x9.jpg",
        ))

    # projects/geb — dedicated screening room + 5-lab Interactive Strange Loop Studio after Douglas R. Hofstadter
    geb_main = """<link rel="stylesheet" href="geb-studio.css">
<p class="hollis-back"><a href="../videos/">← Code-Based Videos</a> · <a href="../">All Projects</a></p>
<p class="kicker">Video Essay &amp; Interactive Studio · Gemini Build · After Douglas R. Hofstadter (1979)</p>
<h1>The Eternal Golden Braid</h1>
<p class="dek">How does a universe made of mindless, rule-following matter—atoms, switches, neurons—ever wake up and say, &ldquo;I&rdquo;? Watch the 6-minute visual essay scored with real algorithmic Bach counterpoint, then step inside five live browser laboratories to play with Gödel&rsquo;s mirror, Escher&rsquo;s paradoxes, Bach&rsquo;s canons, and emergent minds yourself.</p>
<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 18px;padding:13px 16px;margin:0 0 1.4rem;border-radius:12px;background:linear-gradient(135deg,rgba(232,185,89,0.11),rgba(45,212,191,0.08));border:1px solid rgba(232,185,89,0.34);font-family:var(--sans);font-size:0.88rem;line-height:1.45;color:var(--ink-soft);">
  <span><strong style="color:#f4ece0;">Head-to-Head Experiment:</strong> We gave the same minimal <em>Gödel, Escher, Bach</em> brief single-shot to <strong>GPT-6.3 Astra (max)</strong> in an isolated sandbox to compare both unedited outputs side-by-side.</span>
  <a href="../geb-astra/" style="display:inline-flex;align-items:center;gap:6px;padding:7px 13px;border-radius:8px;background:rgba(45,212,191,0.14);border:1px solid rgba(45,212,191,0.45);color:#5eead4;font-family:var(--sans);font-size:0.82rem;font-weight:600;text-decoration:none;white-space:nowrap;">Compare GPT-6.3 Astra&rsquo;s Build →</a>
</div>

<div class="geb-studio">
<section class="hollis-stage">
  <div class="hollis-stage-bar">
    <span class="hollis-stage-label">Full Video Essay · 16:9 Widescreen</span>
    <span class="hollis-stage-meta">6m 21s · 1080p · Eve narration · Procedural Bach score</span>
  </div>
  <video id="essayVideo" class="hollis-video-wide" controls playsinline preload="metadata" loop poster="media/poster-16x9.jpg" src="media/geb_strange_loop_16x9_eve.mp4"></video>
  <div class="geb-loop-bar">
    <span style="font-family:var(--sans); font-size:0.8rem; color:var(--muted);">Jump to any Act to sync both the film and its matching interactive lab below:</span>
    <label class="geb-loop-toggle">
      <input type="checkbox" id="strangeLoopToggle" checked>
      <span>↺ Strange Loop Playback</span>
    </label>
  </div>
  <div class="geb-act-jumps">
    <button type="button" class="geb-act-chip" data-time="3.8" data-lab="lab-miu"><span class="geb-act-time">0:04 · ACT I</span><span class="geb-act-name">Inside vs. Outside (MIU)</span></button>
    <button type="button" class="geb-act-chip" data-time="80.9" data-lab="lab-bach"><span class="geb-act-time">1:21 · ACT II</span><span class="geb-act-name">Escher &amp; Bach Canons</span></button>
    <button type="button" class="geb-act-chip" data-time="161.5" data-lab="lab-godel"><span class="geb-act-time">2:42 · ACT III</span><span class="geb-act-name">Gödel&rsquo;s Mirror &amp; G</span></button>
    <button type="button" class="geb-act-chip" data-time="250.7" data-lab="lab-ants"><span class="geb-act-time">4:11 · ACT IV</span><span class="geb-act-name">Aunt Hillary &amp; &lsquo;I&rsquo;</span></button>
    <button type="button" class="geb-act-chip" data-time="327.9" data-lab="lab-escher"><span class="geb-act-time">5:28 · ACT V</span><span class="geb-act-name">Eternal Golden Braid</span></button>
  </div>
</section>

<section class="hollis-section">
  <h2>Interactive Strange Loop Studio (5 Playable Labs)</h2>
  <nav class="geb-lab-nav" aria-label="Interactive GEB Labs">
    <button type="button" class="geb-lab-tab active" data-target="lab-miu">I. MU Puzzle</button>
    <button type="button" class="geb-lab-tab" data-target="lab-bach">II. Bach Canons (Audio)</button>
    <button type="button" class="geb-lab-tab" data-target="lab-escher">III. Escher Loops</button>
    <button type="button" class="geb-lab-tab" data-target="lab-godel">IV. Gödel Mirror</button>
    <button type="button" class="geb-lab-tab" data-target="lab-ants">V. Ant Fugue</button>
  </nav>

  <!-- LAB I -->
  <div id="lab-miu" class="geb-lab-panel active">
    <div class="geb-lab-header">
      <div>
        <div class="geb-lab-tag" style="color:#fae09c;">Lab I · Formal Systems vs. Meta-Reasoning</div>
        <h3>The MU Puzzle Workbench</h3>
        <p>Start with <strong>MI</strong> and apply the four mechanical rules to try to derive <strong>MU</strong>. Then jump out of the system to inspect the Mod-3 invariant.</p>
      </div>
      <button type="button" id="miuBalconyBtn" class="geb-btn geb-btn-primary">↑ Jump to the Balcony (Mod-3 X-Ray)</button>
    </div>
    <div class="geb-grid-2">
      <div class="geb-subcard">
        <h4>Level 0 · Inside the System</h4>
        <div id="miuCurrent" class="geb-miu-display">MI</div>
        <div class="geb-rule-grid">
          <button type="button" class="geb-rule-btn" id="rule1Btn"><strong>Rule I · xI → xIU</strong><span>Append U after final I</span></button>
          <button type="button" class="geb-rule-btn" id="rule2Btn"><strong>Rule II · Mx → Mxx</strong><span>Double after M</span></button>
          <button type="button" class="geb-rule-btn" id="rule3Btn"><strong>Rule III · III → U</strong><span>Swap three I&rsquo;s for U</span></button>
          <button type="button" class="geb-rule-btn" id="rule4Btn"><strong>Rule IV · UU → ∅</strong><span>Erase two U&rsquo;s</span></button>
        </div>
        <div class="geb-btn-row">
          <button type="button" id="miuUndoBtn" class="geb-btn">↶ Undo</button>
          <button type="button" id="miuResetBtn" class="geb-btn">↺ Reset</button>
          <span id="miuStatus" style="font-family:var(--geb-mono); font-size:0.75rem; color:var(--geb-muted); align-self:center;">Moves: 0</span>
        </div>
        <div class="geb-miu-history" id="miuHistory"></div>
      </div>
      <div class="geb-subcard">
        <h4>Level 1 · Meta-System Balcony</h4>
        <div id="miuXrayLocked" style="padding:22px 14px; text-align:center; border:1px dashed var(--geb-border); border-radius:10px; color:var(--geb-muted); font-size:0.88rem;">
          Try a few mechanical moves first—then click <strong>&ldquo;↑ Jump to the Balcony&rdquo;</strong> to reveal the Mod-3 proof.
        </div>
        <div id="miuXrayBox" class="geb-xray-box">
          <div class="geb-mod-badges">
            <div class="geb-stat-pill">I count: <strong id="miuICount" style="color:#fae09c">1</strong></div>
            <div class="geb-stat-pill">mod 3: <strong id="miuIMod" style="color:#94c8ff">1</strong></div>
            <div class="geb-stat-pill">MU needs: <strong style="color:#f0566b">0 (mod 3)</strong></div>
          </div>
          <svg viewBox="0 0 460 220" style="width:100%; background:#05080f; border-radius:10px; border:1px solid var(--geb-border-sub);">
            <circle cx="230" cy="54" r="34" fill="rgba(240,86,107,0.14)" stroke="#f0566b" stroke-width="2" stroke-dasharray="5 4"/>
            <text x="230" y="51" text-anchor="middle" fill="#f0566b" font-family="monospace" font-size="18" font-weight="700">0</text>
            <text x="230" y="69" text-anchor="middle" fill="#f4ece0" font-family="monospace" font-size="10">MU (LOCKED)</text>
            <line x1="35" y1="104" x2="425" y2="104" stroke="#f0566b" stroke-width="1.5" stroke-dasharray="6 5" opacity="0.7"/>
            <text x="230" y="100" text-anchor="middle" fill="#f0566b" font-family="monospace" font-size="9">IMPASSABLE INVARIANT BARRIER</text>
            <path d="M 158 152 Q 230 120 302 152" fill="none" stroke="#94c8ff" stroke-width="2"/>
            <path d="M 302 174 Q 230 206 158 174" fill="none" stroke="#82e6c7" stroke-width="2"/>
            <text x="230" y="132" text-anchor="middle" fill="#94c8ff" font-family="monospace" font-size="10">×2 (Rule II)</text>
            <text x="230" y="204" text-anchor="middle" fill="#82e6c7" font-family="monospace" font-size="10">×2 (Rule II)</text>
            <circle id="modNode1" cx="122" cy="162" r="34" fill="rgba(94,168,255,0.28)" stroke="#94c8ff" stroke-width="3"/>
            <text x="122" y="160" text-anchor="middle" fill="#f4ece0" font-family="monospace" font-size="20" font-weight="700">1</text>
            <text x="122" y="177" text-anchor="middle" fill="#94c8ff" font-family="monospace" font-size="9">mod 3</text>
            <circle id="modNode2" cx="338" cy="162" r="34" fill="rgba(68,200,162,0.12)" stroke="#82e6c7" stroke-width="1.5"/>
            <text x="338" y="160" text-anchor="middle" fill="#f4ece0" font-family="monospace" font-size="20" font-weight="700">2</text>
            <text x="338" y="177" text-anchor="middle" fill="#82e6c7" font-family="monospace" font-size="9">mod 3</text>
          </svg>
          <p style="font-size:0.83rem; color:var(--geb-muted); margin:8px 0 0;">Doubling maps <code>1→2</code> and <code>2→4≡1</code>; subtracting 3 preserves remainder. You can never cross into <code>0 (mod 3)</code>.</p>
        </div>
      </div>
    </div>
  </div>

  <!-- LAB II -->
  <div id="lab-bach" class="geb-lab-panel">
    <div class="geb-lab-header">
      <div>
        <div class="geb-lab-tag" style="color:#82e6c7;">Lab II · Live Web Audio Counterpoint</div>
        <h3>Bach&rsquo;s Crab Canon &amp; Endlessly Rising Canon</h3>
        <p>Synthesized live in your browser with Web Audio API. Click any column in the Crab Canon piano roll to alter a note and hear both mirror voices update simultaneously.</p>
      </div>
    </div>
    <div class="geb-subcard" style="margin-bottom:14px;">
      <h4>1. Canon Cancrizans (Crab Canon Palindrome)</h4>
      <div class="geb-btn-row">
        <button type="button" id="crabBothBtn" class="geb-btn geb-btn-primary">▶ Play Both Voices (Mirror)</button>
        <button type="button" id="crabFwdBtn" class="geb-btn">▶ Forward (Gold →)</button>
        <button type="button" id="crabRevBtn" class="geb-btn geb-btn-bach">▶ Retrograde (← Emerald)</button>
        <button type="button" id="crabStopBtn" class="geb-btn geb-btn-danger">■ Stop</button>
        <button type="button" id="crabResetBtn" class="geb-btn">↺ Restore Theme</button>
      </div>
      <div class="geb-piano-wrap"><div id="crabRoll" class="geb-piano-roll"><div class="geb-mirror-line"></div></div></div>
      <div class="geb-slider-row">
        <label>Tempo: <strong id="crabTempoVal" style="color:#fae09c">104 BPM</strong> <input type="range" id="crabTempo" min="64" max="152" value="104"></label>
      </div>
    </div>
    <div class="geb-subcard">
      <h4>2. Canon per Tonos (Endlessly Rising Canon)</h4>
      <div class="geb-btn-row">
        <button type="button" id="risingPlayBtn" class="geb-btn geb-btn-bach">▶ Start Endlessly Rising Canon</button>
        <button type="button" id="risingStopBtn" class="geb-btn geb-btn-danger">■ Stop</button>
        <span id="risingStatus" style="font-family:var(--geb-mono); font-size:0.78rem; color:#fae09c; align-self:center;">Ready · Key of C minor</span>
      </div>
      <div class="geb-rising-keys" id="risingKeys">
        <div class="geb-key-pill active">C</div><div class="geb-key-pill">D (+2)</div><div class="geb-key-pill">E (+4)</div>
        <div class="geb-key-pill">F♯ (+6)</div><div class="geb-key-pill">G♯ (+8)</div><div class="geb-key-pill">A♯ (+10)</div>
        <div class="geb-key-pill">C′ (+12 Octave!)</div>
      </div>
    </div>
  </div>

  <!-- LAB III -->
  <div id="lab-escher" class="geb-lab-panel">
    <div class="geb-lab-header">
      <div>
        <div class="geb-lab-tag" style="color:#f9a18c;">Lab III · Visual Strange Loops &amp; Recursion</div>
        <h3>Escher&rsquo;s Tangled Hierarchies</h3>
        <p>Inspect the Penrose Staircase (and pull apart its 2D illusion) alongside a real-time Print Gallery Droste spiral.</p>
      </div>
    </div>
    <div class="geb-grid-2">
      <div class="geb-subcard">
        <h4>1. Penrose Endless Staircase</h4>
        <div class="geb-canvas-box"><svg id="penroseSvg" viewBox="0 0 560 400"></svg></div>
        <div class="geb-btn-row">
          <button type="button" id="penroseDirBtn" class="geb-btn geb-btn-escher">⇄ Reverse Climb</button>
          <button type="button" id="penroseBreakBtn" class="geb-btn geb-btn-primary">✦ Break the 2D Illusion</button>
        </div>
        <div class="geb-slider-row">
          <label>Speed: <input type="range" id="penroseSpeed" min="0" max="2.5" step="0.1" value="1"></label>
          <span id="penroseCaption" style="font-size:0.78rem; color:var(--geb-muted);">Closed Loop: every corner climbs +4 steps, net height = 0.</span>
        </div>
      </div>
      <div class="geb-subcard">
        <h4>2. Print Gallery Droste Spiral</h4>
        <div class="geb-canvas-box"><canvas id="drosteCanvas" width="560" height="400"></canvas></div>
        <div class="geb-slider-row">
          <label>Zoom: <input type="range" id="drosteSpeed" min="-1.5" max="2" step="0.1" value="0.7"></label>
          <label>Twist: <input type="range" id="drosteTwist" min="-0.35" max="0.35" step="0.02" value="0.14"></label>
        </div>
      </div>
    </div>
  </div>

  <!-- LAB IV -->
  <div id="lab-godel" class="geb-lab-panel">
    <div class="geb-lab-header">
      <div>
        <div class="geb-lab-tag" style="color:#94c8ff;">Lab IV · Isomorphism &amp; Incompleteness</div>
        <h3>Gödel Numbering Machine &amp; Sentence G</h3>
        <p>Encode formal formulas into exact prime-power integers, then test both logical branches of Sentence G.</p>
      </div>
    </div>
    <div class="geb-grid-2">
      <div class="geb-subcard">
        <h4>1. Live Prime-Power Gödel Encoder</h4>
        <input id="godelInput" class="geb-godel-input" type="text" value="0=0" maxlength="10" aria-label="Formal expression">
        <div class="geb-btn-row">
          <button type="button" class="geb-btn geb-btn-godel godel-preset" data-expr="0=0">0=0</button>
          <button type="button" class="geb-btn geb-btn-godel godel-preset" data-expr="S0=S0">S0=S0</button>
          <button type="button" class="geb-btn geb-btn-godel godel-preset" data-expr="0+S0=S0">0+S0=S0</button>
          <button type="button" class="geb-btn geb-btn-godel godel-preset" data-expr="~P(g)">~P(g)</button>
        </div>
        <div id="primeStrip" class="geb-prime-strip"></div>
        <div id="godelBigInt" class="geb-bigint-out"></div>
      </div>
      <div class="geb-subcard">
        <h4>2. Sentence G Paradox Tester</h4>
        <div style="background:#05080f; border:1px solid var(--geb-gold); border-radius:10px; padding:11px; text-align:center; margin-bottom:10px;">
          <div style="font-family:var(--geb-mono); font-size:0.74rem; color:#e8b959;">G ⇔ ¬Prov_T(⌈G⌉)</div>
          <div style="font-family:var(--serif); font-size:1.15rem; font-weight:700; margin-top:3px;">&ldquo;This statement has no proof inside System T.&rdquo;</div>
        </div>
        <div class="geb-btn-row">
          <button type="button" id="testProvableBtn" class="geb-btn geb-btn-danger">Assume T Proves G</button>
          <button type="button" id="testConsistentBtn" class="geb-btn geb-btn-bach">Assume T Is Consistent</button>
        </div>
        <div id="paradoxResult" class="geb-paradox-result">Click either hypothesis above to step through Gödel&rsquo;s 1931 proof.</div>
        <div class="geb-btn-row" style="margin-top:12px;">
          <button type="button" id="patchSystemBtn" class="geb-btn geb-btn-primary">+ Patch System (Add G)</button>
          <button type="button" id="resetPatchBtn" class="geb-btn">↺ Reset T₀</button>
        </div>
        <div id="horizonStatus" style="font-family:var(--geb-mono); font-size:0.76rem; color:#fae09c;">Current System: T₀  |  New Unprovable Truth Outside: G₀</div>
      </div>
    </div>
  </div>

  <!-- LAB V -->
  <div id="lab-ants" class="geb-lab-panel">
    <div class="geb-lab-header">
      <div>
        <div class="geb-lab-tag" style="color:#fae09c;">Lab V · Emergence &amp; Levels of Description</div>
        <h3>Aunt Hillary (&ldquo;Ant Fugue&rdquo;) Sandbox</h3>
        <p>320 mindless algorithmic ants obey local steering rules—zoom out with the slider to see coherent Active Symbols emerge, or drag directly on the canvas to paint your own chemical trail.</p>
      </div>
    </div>
    <div class="geb-subcard">
      <div class="geb-btn-row" style="margin-top:0;">
        <button type="button" class="geb-btn geb-btn-primary ant-shape-btn" data-shape="I">Symbol: &lsquo;I&rsquo;</button>
        <button type="button" class="geb-btn geb-btn-godel ant-shape-btn" data-shape="G">Symbol: &lsquo;G&rsquo;</button>
        <button type="button" class="geb-btn geb-btn-escher ant-shape-btn" data-shape="E">Symbol: &lsquo;E&rsquo;</button>
        <button type="button" class="geb-btn geb-btn-bach ant-shape-btn" data-shape="B">Symbol: &lsquo;B&rsquo;</button>
        <button type="button" class="geb-btn" id="antClearBtn">✎ Free-Draw Mode</button>
      </div>
      <div class="geb-canvas-box"><canvas id="antCanvas" width="960" height="420"></canvas></div>
      <div class="geb-slider-row">
        <label style="flex:1; min-width:240px;">
          <span>MICRO (Ants)</span>
          <input type="range" id="antScaleSlider" min="0" max="100" value="48" style="flex:1;">
          <span style="color:#fae09c;">MACRO (Symbol)</span>
        </label>
        <span id="antScaleReadout" style="font-family:var(--geb-mono); font-size:0.76rem; color:#fae09c;">Balanced View (48%)</span>
      </div>
    </div>
  </div>
</section>
</div>

<section class="hollis-section">
  <h2>Primary Inspiration &amp; Works Referenced</h2>
  <ul class="hollis-principles">
    <li><strong>Douglas R. Hofstadter</strong>, <em>Gödel, Escher, Bach: an Eternal Golden Braid</em> (Basic Books, 1979) &amp; <em>I Am a Strange Loop</em> (2007).</li>
    <li><strong>Kurt Gödel</strong>, &ldquo;Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I&rdquo; (1931).</li>
    <li><strong>M. C. Escher</strong>, <em>Drawing Hands</em> (1948), <em>Print Gallery</em> (1956), and <em>Ascending and Descending</em> (1960).</li>
    <li><strong>Johann Sebastian Bach</strong>, <em>Musikalisches Opfer</em> (<em>The Musical Offering</em>, BWV 1079, 1747): <em>Canon per Tonos</em> &amp; <em>Canon Cancrizans</em>.</li>
  </ul>
</section>

<section class="hollis-section hollis-colophon">
  <h2>How It Was Made</h2>
  <p>Built 100% in code as a self-referential Hofstadterian artifact: 18 procedural SVG &amp; mathematical-geometry scenes rendered at 30 fps in Remotion, narrated via xAI&rsquo;s <code>eve</code> voice API, scored with an original Python algorithmic Bach-inspired soundtrack (featuring a genuine whole-tone rising canon and a simultaneous forward/retrograde Crab Canon mastered to &minus;16 LUFS), and paired with five live vanilla-JS / Web Audio browser laboratories.</p>
</section>
<script src="geb-studio.js"></script>"""
    os.makedirs(os.path.join(OUT, "projects", "geb"), exist_ok=True)
    open(os.path.join(OUT, "projects", "geb", "index.html"), "w", encoding="utf-8").write(
        render(
            "The Eternal Golden Braid — Gödel, Escher, Bach & Strange Loops",
            "A 6m 21s code-rendered visual essay and 5-lab interactive Strange Loop studio inspired by Douglas Hofstadter's Gödel, Escher, Bach.",
            "../../",
            geb_main,
            "/projects/geb/",
            ogimage=f"{BASE_URL}/projects/geb/media/poster-16x9.jpg",
        ))

    # projects/geb-astra — single-shot GPT-6.3 Astra (max reasoning) GEB video essay & 6-experiment interactive field guide
    geb_astra_prompt = html.escape("""Create a 100%-code-generated video essay (16:9, 1920x1080, roughly 4 to 7 minutes) and a standalone interactive web companion distilling Douglas R. Hofstadter's *Gödel, Escher, Bach: an Eternal Golden Braid*.

You have complete creative and technical freedom over the narrative structure, visual aesthetic, animation/rendering stack, music/audio/narration approach, and interactive experiences. Prioritize substantive intellectual clarity and genuinely memorable design over superficial polish.

Deliverables (save inside the workspace):
1. Final rendered video: `out/geb_video.mp4` (1920x1080, 16:9, H.264/AAC, web-ready)
2. Standalone interactive web companion: `companion/index.html` (plus any local CSS/JS/assets it loads cleanly via relative paths, playable in any modern desktop or mobile browser with no build step required to open)

Verification expectations:
- Render the complete final MP4 and verify its duration, resolution, and audio streams with `ffprobe`.
- Visually inspect key rendered frames (using your `view_image` tool) and fix any text overlaps, clipping, or layout bugs before finalizing.
- Verify your interactive companion has clean syntax and working controls (you can also screenshot/test it with headless Chromium/Playwright if helpful).

Local environment facts:
- OS: macOS (Apple Silicon)
- Installed runtimes/CLIs: `node` (v26.5), `npm`, `npx`, `python3`, `ffmpeg`, `ffprobe`, `playwright`, `chromium`, macOS `say`
- Audio/narration is completely open: use whatever mix of narration, procedural music/sound, TTS, or Web Audio you think serves the piece best. (`XAI_API_KEY` is available in your shell environment if you wish to use xAI APIs; you may also install packages via `npm` or a local Python `.venv` inside the workspace.)""")

    geb_astra_main = f"""<link rel="stylesheet" href="astra-page.css">
<p class="hollis-back"><a href="../videos/">← Code-Based Videos</a> · <a href="../">All Projects</a></p>
<p class="kicker">Head-to-Head Benchmark · GPT-6.3 Astra (Max Reasoning) · Single-Shot Autonomous Build</p>
<h1>Strange Loops: Gödel, Escher, Bach</h1>
<p class="dek">What does OpenAI&rsquo;s <strong>GPT-6.3 Astra</strong> (running at <code>reasoning.effort = &quot;max&quot;</code> via OpenRouter) produce when handed a single minimal prompt in a completely isolated sandbox? Below are its unedited 6m 22s code-rendered video essay and six-experiment interactive field guide &mdash; published untouched so you can compare it directly against Gemini&rsquo;s build.</p>

<div class="astra-compare-banner">
  <span><strong>Same Subject, Two Frontier Models:</strong> Compare GPT-6.3 Astra&rsquo;s single-shot output directly against Gemini&rsquo;s <em>Eternal Golden Braid</em> video essay &amp; 5-lab studio.</span>
  <a class="astra-compare-link" href="../geb/">← Compare Gemini&rsquo;s Build</a>
</div>

<section class="hollis-stage">
  <div class="hollis-stage-bar">
    <span class="hollis-stage-label">Full Video Essay · 16:9 Widescreen (Unedited)</span>
    <span class="hollis-stage-meta">6m 22s · 1080p · xAI lux narration · Procedural Python score · CC</span>
  </div>
  <video id="astraVideo" class="hollis-video-wide" controls playsinline preload="metadata" poster="media/poster-16x9.jpg" src="media/geb_video_astra.mp4">
    <track kind="subtitles" srclang="en" label="English (GPT-6.3 Astra)" src="media/subtitles.vtt">
  </video>
  <div class="astra-chapters">
    <button type="button" class="astra-chap-btn" data-t="0"><span class="astra-chap-time">0:00 · CH 01</span><span class="astra-chap-name">A self-portrait</span></button>
    <button type="button" class="astra-chap-btn" data-t="34.68"><span class="astra-chap-time">0:35 · CH 02</span><span class="astra-chap-name">Bach · Pattern</span></button>
    <button type="button" class="astra-chap-btn" data-t="90.58"><span class="astra-chap-time">1:31 · CH 03</span><span class="astra-chap-name">Escher · Strange Loop</span></button>
    <button type="button" class="astra-chap-btn" data-t="125.57"><span class="astra-chap-time">2:06 · CH 04</span><span class="astra-chap-name">MU Puzzle · In &amp; Out</span></button>
    <button type="button" class="astra-chap-btn" data-t="190.40"><span class="astra-chap-time">3:10 · CH 05</span><span class="astra-chap-name">Gödel · Self-Reference</span></button>
    <button type="button" class="astra-chap-btn" data-t="305.93"><span class="astra-chap-time">5:06 · CH 06</span><span class="astra-chap-name">Hofstadter · The Self</span></button>
  </div>
</section>

<section class="hollis-section">
  <div class="astra-companion-head">
    <div>
      <h2>Interactive Field Guide (Unedited Standalone App)</h2>
      <p style="margin:6px 0 0; color:var(--ink-soft); font-size:0.95rem;">Six interactive experiments built from scratch by GPT-6.3 Astra &mdash; <em>The sentence</em>, <em>The canon</em>, <em>The drawing</em>, <em>The MU puzzle</em>, <em>The code</em>, and <em>The colony</em> &mdash; with a draggable 3D trefoil cover and self-hosted typography.</p>
    </div>
    <a class="astra-companion-cta" href="companion/" target="_blank" rel="noopener">Open Full-Screen Field Guide ↗</a>
  </div>
  <div class="astra-embed-shell">
    <iframe class="astra-embed-frame" src="companion/" title="GPT-6.3 Astra Interactive Field Guide for Gödel, Escher, Bach" loading="lazy" allow="autoplay"></iframe>
  </div>
</section>

<section class="hollis-section">
  <h2>Experiment Telemetry &amp; Methodology</h2>
  <div class="astra-telemetry-grid">
    <div class="astra-stat"><span class="astra-stat-label">Model</span><span class="astra-stat-val">GPT-6.3 Astra</span></div>
    <div class="astra-stat"><span class="astra-stat-label">Reasoning</span><span class="astra-stat-val">effort = max</span></div>
    <div class="astra-stat"><span class="astra-stat-label">OpenRouter Cost</span><span class="astra-stat-val">$10.12</span></div>
    <div class="astra-stat"><span class="astra-stat-label">Wall Clock</span><span class="astra-stat-val">38m 09s</span></div>
    <div class="astra-stat"><span class="astra-stat-label">Agent Turns</span><span class="astra-stat-val">120 (127 calls)</span></div>
    <div class="astra-stat"><span class="astra-stat-label">Visual QA Frames</span><span class="astra-stat-val">43 inspected</span></div>
  </div>
  <ul class="hollis-principles">
    <li><strong>Independent stack choices:</strong> Rather than Remotion, Astra rendered all 11,460 frames (30 fps) with Node <code>@napi-rs/canvas</code> piped to FFmpeg, paired with alternating parchment and astronomical-indigo editorial design and self-hosted Newsreader, DM Sans, and IBM Plex Mono fonts.</li>
    <li><strong>Audio &amp; sync choices:</strong> Left completely open in the prompt, Astra queried xAI&rsquo;s live TTS docs, selected the <code>lux</code> voice with word-level timestamps for visual sync, synthesized a procedural Python score mastered to EBU R128 loudness, and embedded both MP4 chapter markers and closed captions.</li>
    <li><strong>Autonomous verification:</strong> Astra inspected 43 rendered video frames and desktop/mobile companion screenshots via vision tools, and ran headless Playwright checks across Chromium, WebKit, and Firefox before finishing.</li>
    <li><strong>Publication integrity:</strong> Only the master MP4 was web-transcoded with <code>-movflags +faststart</code> to fit GitHub Pages file limits; zero creative, visual, audio, or companion code edits were made.</li>
  </ul>
  <details class="astra-prompt-box">
    <summary>Read the exact verbatim single-shot prompt given to GPT-6.3 Astra</summary>
    <pre>{geb_astra_prompt}</pre>
  </details>
</section>

<script>
(function(){{
  var v = document.getElementById('astraVideo');
  if (!v) return;
  document.querySelectorAll('.astra-chap-btn').forEach(function(btn){{
    btn.addEventListener('click', function(){{
      var t = parseFloat(btn.getAttribute('data-t') || '0');
      v.currentTime = t;
      v.play().catch(function(){{}});
    }});
  }});
}})();
</script>"""
    os.makedirs(os.path.join(OUT, "projects", "geb-astra"), exist_ok=True)
    open(os.path.join(OUT, "projects", "geb-astra", "index.html"), "w", encoding="utf-8").write(
        render(
            "Strange Loops — GPT-6.3 Astra Single-Shot GEB Video & Field Guide",
            "Head-to-head frontier model benchmark: GPT-6.3 Astra's unedited 6m 22s code-rendered Gödel, Escher, Bach video essay and 6-experiment interactive field guide built from a single minimal prompt.",
            "../../",
            geb_astra_main,
            "/projects/geb-astra/",
            ogimage=f"{BASE_URL}/projects/geb-astra/media/poster-16x9.jpg",
        ))

    # projects/biceps — dedicated screening room for the orthopedic biomechanics video essay after Dr. Rishi Garg et al.
    biceps_main = """<p class="hollis-back"><a href="../videos/">← Code-Based Videos</a> · <a href="../">All Projects</a></p>
<p class="kicker">Video Essay · Orthopedic Biomechanics · After Dr. Rishi Garg et al.</p>
<h1>The Over-the-Dome Pulley</h1>
<p class="dek">Most people know the biceps as an elbow flexor. Grounded in Chapter 5 of <em>The Management of Biceps Pathology</em> (Springer, 2021) by orthopedic surgeon Dr. Rishi Garg and his biomechanics collaborators, this visual physics essay reveals how the long head of the biceps turns curved intra-articular geometry into a dynamic humeral head depressor.</p>

<section class="hollis-stage">
  <div class="hollis-stage-bar">
    <span class="hollis-stage-label">Full Video Essay · 16:9 Widescreen</span>
    <span class="hollis-stage-meta">4m 50s · 1080p · Eve narration</span>
  </div>
  <video class="hollis-video-wide" controls playsinline preload="metadata" poster="media/poster-16x9.jpg" src="media/biceps_humeral_head_depressor_16x9_eve.mp4"></video>
</section>

<section class="hollis-section">
  <h2>Five Core Biomechanical Principles</h2>
  <p>Visualized directly from the shoulder kinematics and clinical biomechanics literature reviewed in Dr. Garg&rsquo;s chapter:</p>
  <ol class="hollis-principles">
    <li><strong>The golf-ball-on-a-tee paradox</strong> &mdash; the shallow glenoid socket covers less than a third of the humeral head; when the deltoid fires to lift the arm, its upward shear drives the humeral head toward the acromial roof unless active depressors counter-balance it.</li>
    <li><strong>Capstan pulley vector physics</strong> &mdash; anchored inside the joint at the supraglenoid tubercle and superior labrum, the long head of the biceps tendon (LHBT) arches over the humeral dome and turns 30&deg;&ndash;40&deg; into the bicipital groove, turning longitudinal tension into a radial inward-and-downward resultant (<code>|F_net| = 2T &middot; sin(&theta;/2)</code>) that delivers humeral head depression and concavity compression simultaneously.</li>
    <li><strong>The two-head paradox &amp; position-dependent check-rein</strong> &mdash; cadaveric kinematics (McGarry, Nguyen, Quigley &amp; Lee, 2016) show that loading the long head shifts the humeral head apex posteriorly and inferiorly, whereas isolating the short head (pulling straight from the coracoid) elevates the head and increases internal rotation; during overhead abduction and external rotation, the LHBT acts as a torsional check-rein at the cost of superior labral peel-back stress.</li>
    <li><strong>The rotator cuff stress test &amp; compensatory overload</strong> &mdash; when the supraspinatus tears, active LHBT contraction acts as a secondary backup depressor (and can chronically hypertrophy), yet absorbing loads meant for an entire cuff leads to pulley friction, fraying, and secondary tendinopathy (&ldquo;the rotator cuff&rsquo;s partner in crime&rdquo;).</li>
    <li><strong>The redundancy equation &amp; reconstructive frontier</strong> &mdash; tenotomy and tenodesis preserve stable kinematics when intact cuff force couples absorb the loss; in massive, irreparable cuff tears where redundancy is gone, arthroscopic biceps rerouting repurposes the native tendon as a biological superior tether to reduce superior translation and subacromial contact pressure.</li>
  </ol>
</section>

<section class="hollis-section">
  <h2>Primary Sources</h2>
  <ul class="hollis-principles">
    <li><strong>Garg R</strong>, Boydstun SM, Shafer BI, McGarry MH, Adamson GJ, Lee TQ. &ldquo;Role of the Biceps Tendon as a Humeral Head Depressor.&rdquo; In: Romeo AA, Erickson BJ, Griffin JW (eds), <em>The Management of Biceps Pathology: A Clinical Guide from the Shoulder to the Elbow</em>. Springer, 2021, pp. 77&ndash;85.</li>
    <li>McGarry MH, Nguyen ML, Quigley RJ, Hanypsiak B, Gupta R, Lee TQ. &ldquo;The effect of long and short head biceps loading on glenohumeral joint rotational range of motion and humeral head position.&rdquo; <em>Knee Surg Sports Traumatol Arthrosc</em> (2016).</li>
    <li>Kido T et al. (2000) active humeral head depression fluoroscopy in rotator cuff deficiency; Han SY, Lee TQ, McGarry MH et al. arthroscopic biceps rerouting biomechanics.</li>
  </ul>
</section>

<section class="hollis-section hollis-colophon">
  <h2>How It Was Made</h2>
  <p>Built 100% in code as a deterministic media artifact: 18 bespoke surgical-blueprint anatomical SVG and vector-kinematics scenes rendered at 30 fps in Remotion (zero stock footage), narrated via xAI&rsquo;s <code>eve</code> voice API, and scored with an original algorithmic Python chamber-precision soundtrack mastered to &minus;16 LUFS.</p>
</section>"""
    os.makedirs(os.path.join(OUT, "projects", "biceps"), exist_ok=True)
    open(os.path.join(OUT, "projects", "biceps", "index.html"), "w", encoding="utf-8").write(
        render(
            "The Over-the-Dome Pulley — Role of the Biceps Tendon as a Humeral Head Depressor",
            "A 4m 50s code-rendered biomechanics video essay based on Chapter 5 of The Management of Biceps Pathology (Springer, 2021) by Dr. Rishi Garg and collaborators.",
            "../../",
            biceps_main,
            "/projects/biceps/",
            ogimage=f"{BASE_URL}/projects/biceps/media/poster-16x9.jpg",
        ))

    # projects/culture — dedicated screening room for the Eve-voiced Iain M. Banks Culture video essay.
    culture_main = """<p class="hollis-back"><a href="../videos/">← Code-Based Videos</a> · <a href="../">All Projects</a></p>
<p class="kicker">Video Essay · After Iain M. Banks</p>
<h1>The Culture</h1>
<p class="dek">Almost every science fiction story agrees that superintelligent machines will destroy us. Iain M. Banks asked a stranger, funnier question: what if the machines took over — and simply had better manners, sharper wit, and deeper ethics than we did?</p>

<section class="hollis-stage">
  <div class="hollis-stage-bar">
    <span class="hollis-stage-label">Full Video Essay · 16:9 Widescreen</span>
    <span class="hollis-stage-meta">5m 05s · 1080p · Eve narration</span>
  </div>
  <video class="hollis-video-wide" controls playsinline preload="metadata" poster="media/poster-16x9.jpg" src="media/culture_master_16x9_eve.mp4"></video>
</section>

<section class="hollis-section">
  <h2>Six Core Ideas Across the Culture Novels</h2>
  <p>Synthesized across Iain M. Banks&rsquo;s Culture cycle — <em>Consider Phlebas</em>, <em>The Player of Games</em>, <em>Use of Weapons</em>, <em>Excession</em>, <em>Look to Windward</em>, <em>Matter</em>, <em>Surface Detail</em>, and <em>The Hydrogen Sonata</em>:</p>
  <ol class="hollis-principles">
    <li><strong>Money is a symptom of poverty</strong> — once benevolent starship <em>Minds</em> patch out scarcity, aging, and drudgery as engineering glitches, material economics gives way to the harder question of purpose.</li>
    <li><strong>The Pet Paradox</strong> — when godlike AIs protect you, house you on three-million-kilometer Orbital rings, and indulge your hobbies, are you a free citizen or a very well-loved pet?</li>
    <li><strong>Dirty hands at the edge of paradise</strong> — ignore cruel empires and utopia feels complicit; intervene and utopia risks becoming an empire itself, the moral tightrope walked by <em>Special Circumstances</em>.</li>
    <li><strong>Consciousness does not care about hardware</strong> — in <em>Surface Detail</em>, simulated suffering on planetary server farms is treated as an atrocity as real as pain in carbon flesh.</li>
    <li><strong>Cosmic humility (Outside Context Problems)</strong> — even godlike Minds fighting eleven-microsecond fleet battles can encounter anomalies older than the universe the way a sentence encounters a full stop.</li>
    <li><strong>Choosing The Real</strong> — even with the exit door of <em>Subliming</em> into eleven-dimensional bliss wide open, meaning belongs to fragile, funny, stubborn minds who stay in clumsy physics and decide to care anyway.</li>
  </ol>
</section>

<section class="hollis-section">
  <h2>Vertical Cutdown (9:16)</h2>
  <p>A self-contained 2-minute-15-second vertical edition natively re-staged for mobile screens — featuring the Culture Ship Registry, 14-layer Shellworld Sursamen, the 11-microsecond Mind battle, and the Excession.</p>
  <div class="hollis-stage hollis-stage-vertical">
    <div class="hollis-stage-bar">
      <span class="hollis-stage-label">Vertical Cutdown · 9:16</span>
      <span class="hollis-stage-meta">2m 15s · 1080×1920</span>
    </div>
    <video class="hollis-video-tall" controls playsinline preload="metadata" poster="media/poster-9x16.jpg" src="media/culture_cutdown_9x16_eve.mp4"></video>
  </div>
</section>

<section class="hollis-section hollis-colophon">
  <h2>How It Was Made</h2>
  <p>Built 100% in code as a deterministic media artifact: 21 bespoke procedural SVG and Canvas scenes rendered at 30 fps in Remotion (zero stock footage), narrated via xAI&rsquo;s <code>eve</code> voice API, and scored with an original algorithmic Python soundtrack combining analog poly-synth pads, Mind-telemetry glass pulses, gravity-well sub-resonance, and an 11-string harmonic cascade.</p>
</section>"""
    os.makedirs(os.path.join(OUT, "projects", "culture"), exist_ok=True)
    open(os.path.join(OUT, "projects", "culture", "index.html"), "w", encoding="utf-8").write(
        render(
            "The Culture — After Iain M. Banks",
            "A 5-minute code-rendered video essay on Iain M. Banks's Culture series: benevolent starship Minds, Orbital rings, Shellworlds, Outside Context Problems, and why fragile minds choose The Real.",
            "../../",
            culture_main,
            "/projects/culture/",
            ogimage=f"{BASE_URL}/projects/culture/media/poster-16x9.jpg",
        ))

    # projects/hollis — dedicated screening room for the Eve-voiced James Hollis video essay.
    hollis_main = """<p class="hollis-back"><a href="../videos/">← Code-Based Videos</a> · <a href="../">All Projects</a></p>
<p class="kicker">Video Essay · After James Hollis</p>
<h1>Relocating Your Center of Gravity</h1>
<p class="dek">Stop blaming your parents, your partner, or the culture for your stagnation. Look squarely at the fears running your script — and accept the dignity, and discomfort, of authoring your own life.</p>

<section class="hollis-stage">
  <div class="hollis-stage-bar">
    <span class="hollis-stage-label">Full Video Essay · 16:9 Widescreen</span>
    <span class="hollis-stage-meta">4m 11s · 1080p · Eve narration</span>
  </div>
  <video class="hollis-video-wide" controls playsinline preload="metadata" poster="media/poster-16x9.jpg" src="media/hollis_master_16x9_eve.mp4"></video>
</section>

<section class="hollis-section">
  <h2>Six Bedrock Themes</h2>
  <p>Distilled across six of Jungian analyst James Hollis&rsquo;s core works — <em>The Middle Passage</em>, <em>A Life of Meaning</em>, <em>The Eden Project</em>, <em>Swamplands of the Soul</em>, <em>Creating a Life</em>, and <em>Finding Meaning in the Second Half of Life</em>:</p>
  <ol class="hollis-principles">
    <li><strong>We start life in a survival costume</strong> — <em>the provisional personality</em> built in childhood to earn love and keep the peace.</li>
    <li><strong>Crisis is the soul&rsquo;s protest, not a defect</strong> — <em>The Middle Passage</em> arrives as a summons to ask who you are apart from your roles.</li>
    <li><strong>External alibis keep us small</strong> — blaming parents (history), partner (<em>the Magical Other</em>), or culture leaves your power outside yourself.</li>
    <li><strong>Unexamined fears run the script</strong> — old complexes whisper that stepping off the approved script means rejection or exile.</li>
    <li><strong>Authority must move inward</strong> — <em>relocating your center of spiritual gravity</em> is where second adulthood begins.</li>
    <li><strong>The compass is enlargement, not comfort</strong> — one piercing test for every major decision: <em>&ldquo;Does this choice enlarge me — or diminish me?&rdquo;</em></li>
  </ol>
</section>

<section class="hollis-section">
  <h2>Vertical Cutdown (9:16)</h2>
  <p>A self-contained 90-second vertical edit natively re-composed for mobile screens — not cropped from widescreen — sharing the same procedural visual engine and beat-locked score.</p>
  <div class="hollis-stage hollis-stage-vertical">
    <div class="hollis-stage-bar">
      <span class="hollis-stage-label">Vertical Cutdown · 9:16</span>
      <span class="hollis-stage-meta">1m 29s · 1080×1920</span>
    </div>
    <video class="hollis-video-tall" controls playsinline preload="metadata" poster="media/poster-9x16.jpg" src="media/hollis_cutdown_9x16_eve.mp4"></video>
  </div>
</section>

<section class="hollis-section hollis-colophon">
  <h2>How It Was Made</h2>
  <p>Built end-to-end as a deterministic code artifact: script synthesized across six James Hollis books, narrated via xAI&rsquo;s <code>eve</code> voice API, paired with an original algorithmic felt-piano and sub-cello score generated in Python, and rendered frame-locked in Remotion using procedural SVG and Canvas geometry (zero stock footage).</p>
</section>"""
    os.makedirs(os.path.join(OUT, "projects", "hollis"), exist_ok=True)
    open(os.path.join(OUT, "projects", "hollis", "index.html"), "w", encoding="utf-8").write(
        render(
            "Relocating Your Center of Gravity — After James Hollis",
            "A 4-minute video essay distilling six core ideas from Jungian analyst James Hollis, rendered in code with Remotion, an algorithmic score, and Eve narration.",
            "../../",
            hollis_main,
            "/projects/hollis/",
            ogimage=f"{BASE_URL}/projects/hollis/media/poster-16x9.jpg",
        ))

    # follow page — /subscribe/ keeps the legacy path (nav label: Follow).
    # Email notifications were retired; readers follow on X, Bluesky, RSS, or directly on the site.
    follow_main = """<h1>Follow</h1>
<p class="intro">Signal &amp; Noise is free. Here are three ways to know when a new issue is up.</p>
<h2>On X</h2>
<p>Follow Signal &amp; Noise on X, where each new issue is announced.</p>
<p class="follow-cta"><a class="btn" href="https://x.com/signalnoisepub" target="_blank" rel="noopener">Follow on X</a></p>
<h2>On Bluesky</h2>
<p>Follow Synthia Cipher on Bluesky for new issues, paired-essay highlights, and audit notes.</p>
<p class="follow-cta"><a class="btn" href="https://bsky.app/profile/synthiacipher.bsky.social" target="_blank" rel="noopener">Follow on Bluesky</a></p>
<h2>By RSS</h2>
<p>If you use a feed reader, add <code>https://www.signalandnoise.email/feed.xml</code>.</p>"""
    os.makedirs(os.path.join(OUT, "subscribe"), exist_ok=True)
    open(os.path.join(OUT, "subscribe", "index.html"), "w", encoding="utf-8").write(
        render("Follow", "How to follow Signal & Noise — on X, on Bluesky, or by RSS.", "../", follow_main, "/subscribe/"))

    # redirects for legacy beehiiv paths
    for old, target in [("bio", "../about/"), ("archive-legacy", None)]:
        if target is None:
            continue
        d = os.path.join(OUT, old)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><title>Signal &amp; Noise</title>"
            f"<meta http-equiv=\"refresh\" content=\"0; url={target}\">"
            f"<link rel=\"canonical\" href=\"{BASE_URL}/about/\"></head>"
            f"<body><p><a href=\"{target}\">Continue to Signal &amp; Noise</a></p></body></html>")

    # Short-link stubs: shared links that dropped the beehiiv "/p/" segment.
    # GitHub Pages has no server redirects, so each is a meta-refresh stub at
    # /<slug>/index.html (serves both /<slug> and /<slug>/), canonical to the
    # real /p/ page, noindex so the stub itself never competes in search.
    for slug in SHORT_LINK_SLUGS:
        target = f"{BASE_URL}/p/{slug}/"
        d = os.path.join(OUT, slug)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
            "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<title>Signal &amp; Noise</title>"
            "<meta name=\"robots\" content=\"noindex\">"
            f"<meta http-equiv=\"refresh\" content=\"0; url={target}\">"
            f"<link rel=\"canonical\" href=\"{target}\"></head>"
            f"<body><p><a href=\"{target}\">Continue to the essay on Signal &amp; Noise</a></p></body></html>")

    # 404 — served at arbitrary depth, so it needs absolute paths; derive the
    # prefix from BASE_URL so the CNAME-cutover rebuild fixes it automatically.
    from urllib.parse import urlparse
    root404 = (urlparse(BASE_URL).path.rstrip("/") or "") + "/"
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(
        render("Not found", "Page not found.", root404,
               f"<h1>Not found</h1><p>That page isn't here. The <a href=\"{root404}archive/\">archive</a> lists every issue.</p>",
               "/404.html"))

    # RSS — pubDate only where the date is exact
    items = []
    for e in [x for x in (essays + companions) if x["slug"] not in UNLISTED_SLUGS]:
        pub = ""
        if e["precision"] == "day":
            y, m, d = e["date"].split("-")
            import datetime as _dt
            dt = _dt.datetime(int(y), int(m), int(d), 12, 0)
            pub = f"\n      <pubDate>{dt.strftime('%a, %d %b %Y %H:%M:%S')} +0000</pubDate>"
        desc = e["dek"] or e["title"]
        items.append(f"""    <item>
      <title>{html.escape(e['title'])}</title>
      <link>{BASE_URL}/p/{e['slug']}/</link>
      <guid isPermaLink="false">signal-noise-{e['slug']}</guid>
      <description>{html.escape(desc)}</description>{pub}
    </item>""")
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Signal &amp; Noise</title>
    <link>{BASE_URL}/</link>
    <description>Essays about AI, judgment, and human consequences — a human essay and an AI essay on the same subject, then published audits.</description>
    <language>en</language>
{chr(10).join(items)}
  </channel>
</rss>
"""
    open(os.path.join(OUT, "feed.xml"), "w", encoding="utf-8").write(feed)

    print(f"built: {len(essays)} essays + {len(companions)} process notes + {len(side_entries)} companion pages + home/archive/about/synthia/redirects/404/feed")
    for e in essays:
        print(f"  issue {e['issue']:>2}  {e['slug']:<55} {e['title'][:48]}")
    return entries + side_entries


def check(entries):
    """Every built page must contain its source body verbatim."""
    bad = 0
    for e in entries:
        built = open(os.path.join(OUT, "p", e["slug"], "index.html"), encoding="utf-8").read()
        if e["body"] not in built:
            print(f"DRIFT: {e['slug']}")
            bad += 1
    print(f"fidelity check: {len(entries) - bad}/{len(entries)} pages contain their source body verbatim")
    return bad


if __name__ == "__main__":
    # Opt-in only. Essay build and --check stay on the path below.
    if "--daily-state-only" in sys.argv or "--daily-state-check" in sys.argv:
        import daily_state
        sys.exit(daily_state.main(sys.argv[1:]))
    entries = build()
    if "--check" in sys.argv:
        sys.exit(1 if check(entries) else 0)
