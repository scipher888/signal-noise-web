import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-google-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'a Google researcher warning of an AI Chernobyl'}


def check(ctx):
    return ctx.require('kalshi', r'a Google researcher who warns of an .AI Chernobyl', note='Attributed in a secondary X report.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
