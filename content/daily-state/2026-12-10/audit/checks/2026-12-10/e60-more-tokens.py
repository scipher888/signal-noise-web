import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-more-tokens', 'artifact': 'episode', 'type': 'comparison', 'story': 'Efficiency gains', 'quote': 'the average query used more tokens'}


def check(ctx):
    return ctx.require('openai', r'even though the average query used more tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
