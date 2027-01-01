import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-real-world-bet', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok five', 'quote': 'likely further in real use'}


def check(ctx):
    return ctx.require('natolambert', r'I bet much further behind in real world usage', note='Lambert’s prediction, not an evaluation result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
