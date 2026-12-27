import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-chart-score', 'artifact': 'episode', 'type': 'number', 'story': 'Grok claims', 'quote': 'scoring fifty-six point eight on an Artificial Analysis Intelligence Index chart'}


def check(ctx):
    return ctx.require('spacex', r'Musk posted an internal Artificial Analysis Intelligence Index chart in which Grok 4\.8 scores 56\.8', note='Musk-posted chart, not an Artificial Analysis publication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
