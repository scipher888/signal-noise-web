import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-two-bans', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'two earlier bans over attempts to decrypt thinking tokens'}


def check(ctx):
    return ctx.require('blueemi99', r'getting banned twice earlier for trying to decrypt OpenAI.s thinking tokens', note='Video summary, not independent confirmation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
