import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-pro-geography', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Skydive', 'quote': 'Pro users outside the European Economic Area, the United Kingdom, and Switzerland'}


def check(ctx):
    return ctx.require('openai', r'Pro users outside of the European Economic Area, United Kingdom, and Switzerland')


if __name__ == '__main__':
    run_cli(CLAIM, check)
