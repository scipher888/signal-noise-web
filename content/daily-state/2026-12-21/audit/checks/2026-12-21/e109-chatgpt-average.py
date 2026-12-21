import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-chatgpt-average', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': "ChatGPT's twenty-three-dollar steady mass model"}


def check(ctx):
    return ctx.require('a16z2', r'Average monthly spend per paying household', r'ChatGPT: \$23\b', r'ChatGPT has kept spend per payer steady all year while adding the most paying households', note='The amount is an average, not a listed plan price.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
