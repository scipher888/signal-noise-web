import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-naam-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Chip export controls', 'quote': 'Author Ramez Naam'}


def check(ctx):
    return ctx.require('ramez', r'Ramez Naam.*author|author.*Ramez Naam', note='The snapshot identifies the account and its commentary but not Naam’s author role.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
