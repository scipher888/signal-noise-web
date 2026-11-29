import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-unredacted-report', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR report request', 'quote': 'an unredacted METR safety report'}


def check(ctx):
    return ctx.require('uk', r'unredacted version of an AI safety report', r'Byrne wants a complete, unredacted copy of METR.s November 5 report')


if __name__ == '__main__':
    run_cli(CLAIM, check)
