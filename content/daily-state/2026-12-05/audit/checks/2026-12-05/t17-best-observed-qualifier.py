import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-best-observed-qualifier', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Atlantic-CC dataset', 'quote': 'best observed bits per byte'}


def check(ctx):
    return ctx.require('atlantic', r'best observed (?:bits per byte|BPB\b)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
