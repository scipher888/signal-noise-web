import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e133-ownership-assertion', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': 'Nvidia owns HuggingFace'}


def check(ctx):
    return ctx.require('three_cube', r'\bNvidia owns HuggingFace\.', r'unsupported assertion.*Nvidia owns HuggingFace', note='Only verifies that the X account made the unsupported assertion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
