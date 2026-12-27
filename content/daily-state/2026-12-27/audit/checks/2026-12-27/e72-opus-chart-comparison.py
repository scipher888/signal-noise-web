import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-opus-chart-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok claims', 'quote': 'beating Claude Opus five point five at fifty-five point one'}


def check(ctx):
    return ctx.require('spacex', r'chart in which Grok 4\.8 scores 56\.8', r'The same chart reportedly lists Claude Opus 5\.5 at 55\.1', note='Comparison is confined to the same vendor chart.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
