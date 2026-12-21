import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-verne-cancellation', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'developer Verne canceled all Claude Ultra plans after spending nearly six thousand dollars since March 2024'}


def check(ctx):
    return ctx.require('anthropic2', r'Since March of 2024, I.ve spent \$5,945\.90', r'Today, I.m canceling all of my Claude Ultra subscriptions', note='The author reports the spending and announces cancellation; completion is not independently verified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
