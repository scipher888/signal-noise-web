import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-pre-release-chart-provenance', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok claims', 'quote': 'Self-reported charts on shifting pre-release checkpoints'}


def check(ctx):
    return ctx.require('spacex', r'a pre-release candidate scored 56\.8 on a chart posted by its maker', r'Musk says the model has improved since the chart, so the final number could differ either way')


if __name__ == '__main__':
    run_cli(CLAIM, check)
