import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-real-world-quality-view', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok claims', 'quote': 'Self-reported charts on shifting pre-release checkpoints tell builders almost nothing about real-world quality'}


def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'a pre-release candidate scored 56\.8 on a chart posted by its maker'), 'How informative the chart is for real-world work requires judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
