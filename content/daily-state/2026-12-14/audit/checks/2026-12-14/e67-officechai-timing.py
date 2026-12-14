import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-officechai-timing', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': 'Writing on X and profiled today by OfficeChai'}


def check(ctx):
    return ctx.require('framing', r'Strogatz.*(?:writing|posted) on X', r'OfficeChai.*(?:today|December 14).*Strogatz')


if __name__ == '__main__':
    run_cli(CLAIM, check)
