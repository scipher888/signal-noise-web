import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-update-date', 'artifact': 'episode', 'type': 'number', 'story': 'Claude constitution', 'quote': 'December twenty-first constitution update'}


def check(ctx):
    return ctx.require('wallyrashid', r'on Dec\. 21, Anthropic released a new constitution')


if __name__ == '__main__':
    run_cli(CLAIM, check)
