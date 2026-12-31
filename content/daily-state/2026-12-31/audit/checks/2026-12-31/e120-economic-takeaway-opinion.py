import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-economic-takeaway-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ramp audit', 'quote': "I lean strongly toward Ramp's economic takeaway, with one operational caveat"}


def check(ctx):
    return ctx.need('ramp', ctx.find('ramp', r'open-source models will function as an effective cap'), 'Editorial endorsement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
