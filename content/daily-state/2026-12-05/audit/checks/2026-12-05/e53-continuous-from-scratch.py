import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-continuous-from-scratch', 'artifact': 'episode', 'type': 'qualifier', 'story': 'FLUNG 8B', 'quote': 'a continuous language flow model trained from scratch on roughly one trillion open-source tokens'}


def check(ctx):
    return ctx.require('adnenabdessaied', r'It is a continuous language flow model trained from scratch on ~1T open-source tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
