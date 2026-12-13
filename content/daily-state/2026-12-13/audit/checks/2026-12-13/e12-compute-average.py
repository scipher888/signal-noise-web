import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-compute-average', 'artifact': 'episode', 'type': 'number', 'story': 'AI math manuscripts', 'quote': 'using about three hours of thinking compute per result'}


def check(ctx):
    return ctx.require('openai2', r'On average, each result used three hours of ChatGPT Pro thinking compute with that model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
