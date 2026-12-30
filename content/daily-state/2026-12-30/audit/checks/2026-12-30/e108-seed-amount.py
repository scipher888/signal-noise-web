import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-seed-amount', 'artifact': 'episode', 'type': 'number', 'story': 'Discovery Loop', 'quote': 'a one point two billion dollar seed round'}


def check(ctx):
    return ctx.require('jeff', r'\$1\.2B seed round announced Dec 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
