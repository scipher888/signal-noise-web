import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-prompt-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Moscow recruitment network', 'quote': 'individual prompts looked like ordinary startup work'}


def check(ctx):
    return ctx.require('russia', r'When observed one prompt at a time, most of the operation’s activity on Claude would have seemed routine for a small software company')


if __name__ == '__main__':
    run_cli(CLAIM, check)
