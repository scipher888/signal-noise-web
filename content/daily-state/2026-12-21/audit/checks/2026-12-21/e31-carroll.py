import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-carroll', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'Micah Carroll noted the company is investigating how to prevent employee-initiated safeguard bypasses'}


def check(ctx):
    return ctx.require('openai2', r'Micah Carroll also noted that it.s investigating .how to improve our safeguards against safeguard bypass by employee actions')


if __name__ == '__main__':
    run_cli(CLAIM, check)
