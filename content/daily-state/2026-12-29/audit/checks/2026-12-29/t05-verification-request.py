import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-verification-request', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Foldseek patent filings', 'quote': 'Martin Steinegger still awaits September seventeenth verification'}


def check(ctx):
    return ctx.require('steinegger', r'Verification Program, launched on September 17', r'Steinegger says he applied on the day it opened and still doesn.t have access', note='September 17 is the reported request date, not a promised verification date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
