import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-kokotajlo-affiliation', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI timelines', 'quote': 'AI Futures Project researcher Daniel Kokotajlo'}


def check(ctx):
    return ctx.require('framing', r'AI Futures Project researcher Daniel Kokotajlo|Daniel Kokotajlo.*AI Futures Project', note='The framing does not name the podcast guests.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
