import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-declaude-quote', 'artifact': 'episode', 'type': 'quote', 'story': 'DeClaude backlash', 'quote': 'declaude'}


def check(ctx):
    return ctx.require('unusual_whales', r'Yann LeCun: .Time to declaude\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
