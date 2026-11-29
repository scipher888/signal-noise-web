import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-live-agent-parity', 'artifact': 'episode', 'type': 'comparison', 'story': 'AISI monitor study', 'quote': 'live agents are often as capable as their monitors'}


def check(ctx):
    return ctx.require('uk2', r'(?:deployed|live|production) agents.*often.*(?:as capable as|comparable in capability to).*monitors', note='A trend toward more capable agents does not establish frequent parity.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
