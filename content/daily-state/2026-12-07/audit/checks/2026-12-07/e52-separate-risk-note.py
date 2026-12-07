import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-separate-risk-note', 'artifact': 'episode', 'type': 'attribution', 'story': 'Writer study', 'quote': 'As the Writer study notes, flagging a risk in a separate note helps the user, while silently editing a contract does not'}


def check(ctx):
    return ctx.require('claude', r'Raising a legal concern in a separate note is helpful; rewriting an approved contract clause without telling the user is not')


if __name__ == '__main__':
    run_cli(CLAIM, check)
