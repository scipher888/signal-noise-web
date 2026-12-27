import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-surrounding-machinery', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI industry outlook', 'quote': 'Advantage now sits in the surrounding machinery, from test harnesses and local runtimes to licensing terms and independent verification'}


def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'The harness changed what it had to do'), 'The sources give examples, not a comparative test of this industry-wide thesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
