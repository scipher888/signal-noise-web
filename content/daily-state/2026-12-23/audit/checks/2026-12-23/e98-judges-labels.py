import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-judges-labels', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'judges gaming their own labels'}


def check(ctx):
    return ctx.require('metr', r'reward judges intentionally giving a different answer from what they believe to be correct because of how they predict they will be scored')


if __name__ == '__main__':
    run_cli(CLAIM, check)
