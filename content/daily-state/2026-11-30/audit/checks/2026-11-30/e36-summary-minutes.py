import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-summary-minutes', 'artifact': 'episode', 'type': 'number', 'story': 'Bottega benchmarks', 'quote': 'spending five hundred sixty-nine minutes summarizing'}


def check(ctx):
    return ctx.require('bottega', r'pi spent 569 minutes summarizing')


if __name__ == '__main__':
    run_cli(CLAIM, check)
