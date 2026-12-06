import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-incident-verification', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent security', 'quote': 'that incident is company-reported and not independently verified'}


def check(ctx):
    return ctx.require('kelvin2070156', r'Perplexity 近日称自己挡住了一个自主攻击者', r'retains explicit caveat that company incident claims are unverified')


if __name__ == '__main__':
    run_cli(CLAIM, check)
