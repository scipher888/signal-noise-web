import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-customer-claims-unverified', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'specific customer claims and quotes in that post are unverified in primary sources'}


def check(ctx):
    return ctx.require('choblin29', r'specific enterprise customer claims are not independently verified in fetched primaries', note='This includes the customer statements as reported by the post; the caveat is limited to fetched primaries.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
