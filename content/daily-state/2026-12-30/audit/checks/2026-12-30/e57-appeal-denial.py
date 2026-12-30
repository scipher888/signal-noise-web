import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-appeal-denial', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'a same-day final appeal denial'}


def check(ctx):
    return ctx.require('anthropic2', r'We appealed, and it was rejected the same day as a .final decision.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
