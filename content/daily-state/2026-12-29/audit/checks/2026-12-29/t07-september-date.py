import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-september-date', 'artifact': 'takeaways', 'type': 'number', 'story': 'Foldseek patent filings', 'quote': 'September seventeenth'}


def check(ctx):
    return ctx.require('steinegger', r'Verification Program, launched on September 17\b', r'Steinegger says he applied on the day it opened')


if __name__ == '__main__':
    run_cli(CLAIM, check)
