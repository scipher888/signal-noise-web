import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-lawful-prompts', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'one hundred forty-five lawful business prompts'}


def check(ctx):
    return ctx.require('claude', r'All 145 prompts depict lawful, routine enterprise drafting')


if __name__ == '__main__':
    run_cli(CLAIM, check)
