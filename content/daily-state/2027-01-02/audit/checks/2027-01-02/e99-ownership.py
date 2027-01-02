import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-ownership', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms', 'quote': 'users retain ownership'}


def check(ctx):
    return ctx.require('grok5', r'To the extent permitted by applicable law, and as between you and SpaceXSI, you retain your ownership rights to the User Content', note='As between the parties and to the extent permitted by law.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
