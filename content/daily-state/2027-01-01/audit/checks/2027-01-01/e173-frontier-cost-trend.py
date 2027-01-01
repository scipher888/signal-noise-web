import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e173-frontier-cost-trend', 'artifact': 'episode', 'type': 'comparison', 'story': 'Industry outlook', 'quote': 'building frontier intelligence is getting dramatically cheaper'}


def check(ctx):
    return ctx.need('river', ctx.find('river', r'makes frontier pretraining dramatically more affordable'), 'A company report and selected benchmarks do not establish an industry-wide like-for-like cost trend.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
