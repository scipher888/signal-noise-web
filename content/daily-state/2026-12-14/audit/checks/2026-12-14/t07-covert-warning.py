import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-covert-warning', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic risk update', 'quote': 'warning of strong covert capabilities'}


def check(ctx):
    return ctx.require('thezvi', r'Claim 1 Update: Model 7 has substantially stronger covert capabilities and our evidence and confidence here is weaker')


if __name__ == '__main__':
    run_cli(CLAIM, check)
