import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-sesame-drop', 'artifact': 'episode', 'type': 'comparison', 'story': 'Median query', 'quote': 'a drop about the size of a sesame seed'}


def check(ctx):
    return ctx.require('openai', r'Median: 0\.002 milliliters, a drop about the size of a sesame seed')


if __name__ == '__main__':
    run_cli(CLAIM, check)
