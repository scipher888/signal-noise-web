import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-bpb-range', 'artifact': 'takeaways', 'type': 'number', 'story': 'Atlantic-CC dataset', 'quote': '5.3 to 9.1 percent'}


def check(ctx):
    return ctx.require('atlantic', r'(?=.*(?:bits per byte|\bBPB\b))(?=.*\b5\.3\s*%?\s*(?:[–-]|to)\s*9\.1\s*%)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
