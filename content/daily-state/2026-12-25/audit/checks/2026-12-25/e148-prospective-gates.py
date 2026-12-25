import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e148-prospective-gates', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'Until generalist models pass prospective trials with deterministic guardrails rather than grading well on static or simulated tests'}


def check(ctx):
    return ctx.require('gemini4', r'Strong benchmark scores do not establish readiness for direct diagnostic or acute-care use; clinical deployment requires deterministic safeguards, source checks, clinician review, prospective trials, and regulatory review')


if __name__ == '__main__':
    run_cli(CLAIM, check)
