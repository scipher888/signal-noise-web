import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-verification-wait', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'still awaits verification requested September seventeenth'}


def check(ctx):
    return ctx.require('steinegger', r'Verification Program, launched on September 17', r'Steinegger says he applied on the day it opened and still doesn.t have access', note='Self-reported wait for access; the form was later described as an expression of interest.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
