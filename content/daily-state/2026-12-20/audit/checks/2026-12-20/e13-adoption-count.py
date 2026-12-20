import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-adoption-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude boycott', 'quote': 'an unverified X search reported four hundred eighty-six adopting repositories'}


def check(ctx):
    return ctx.require('texhnogatsby', r'I found 486 repos with the .MIT \+ NO CLAUDE. licence', r'self-reported search count not independently audited')


if __name__ == '__main__':
    run_cli(CLAIM, check)
