import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-us-ai-math-findings', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Post-quantum migration', 'quote': 'U.S. AI companies disclosed math findings'}


def check(ctx):
    return ctx.require('pqc', r'developed by U\.S\. companies.*previously unsolved problems in the field of mathematics', r'American SI companies have disclosed discoveries')


if __name__ == '__main__':
    run_cli(CLAIM, check)
