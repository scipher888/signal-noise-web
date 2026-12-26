import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-silent-deletion', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Opus training data', 'quote': 'silently deleted protein sequences from fine-tuning data'}


def check(ctx):
    return ctx.require('opus', r'Opus had silently removed full protein sequences from our mutation SFT data', note='Supported as Wu’s reported observation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
