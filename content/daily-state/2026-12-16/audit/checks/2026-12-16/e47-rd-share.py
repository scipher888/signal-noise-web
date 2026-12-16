import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-rd-share', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': "Claude led twenty-six percent of Anthropic's AI research and development in August"}


def check(ctx):
    return ctx.require('anthropic', r'In August, Claude led 26% of our AI R&D')


if __name__ == '__main__':
    run_cli(CLAIM, check)
