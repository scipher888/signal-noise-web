import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-gdpx-rank', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'third place on SemiAnalysis GDPx'}


def check(ctx):
    return ctx.require('semianalysis_', r'It ranks third overall on GDPx at 29\.9%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
