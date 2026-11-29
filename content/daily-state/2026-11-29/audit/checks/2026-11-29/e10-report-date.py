import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-report-date', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic audit', 'quote': 'a November 5th report from the safety group METR'}


def check(ctx):
    return ctx.require('uk', r'METR.s November 5 report', r'METR, an AI safety organization')


if __name__ == '__main__':
    run_cli(CLAIM, check)
