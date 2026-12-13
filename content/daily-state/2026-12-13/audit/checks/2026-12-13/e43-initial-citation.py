import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-initial-citation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math manuscripts', 'quote': 'without initial citation'}


def check(ctx):
    return ctx.require('hn', r'includes several of our published results without citation', r'The abc paper now acknowledges that prior work', note='Reported in community discussion; not a direct inspection of version history.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
