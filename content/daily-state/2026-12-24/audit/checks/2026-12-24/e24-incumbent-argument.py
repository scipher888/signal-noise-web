import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-incumbent-argument', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal AI agency', 'quote': 'open-source advocates argue frontier-only licensing entrenches incumbents'}


def check(ctx):
    return ctx.require('natolambert', r'licens\w*.*(?:entrench|protect|favor)\w*.*incumbents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
