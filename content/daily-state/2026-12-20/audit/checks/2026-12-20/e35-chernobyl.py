import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-chernobyl', 'artifact': 'episode', 'type': 'quote', 'story': 'Safety departures', 'quote': 'AI Chernobyl'}


def check(ctx):
    return ctx.require('kalshi', r'“AI Chernobyl”')


if __name__ == '__main__':
    run_cli(CLAIM, check)
