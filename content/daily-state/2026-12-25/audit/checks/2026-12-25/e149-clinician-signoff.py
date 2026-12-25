import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e149-clinician-signoff', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind medical preprint', 'quote': 'the right posture is cautious workflow assistance under clinician sign-off, not autonomy'}


def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'clinical deployment requires deterministic safeguards, source checks, clinician review, prospective trials, and regulatory review'), 'This is a recommendation, not a benchmark finding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
