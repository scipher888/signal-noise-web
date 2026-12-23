import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-risk-update-term', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'Anthropic called whistle-swallowing in its December risk update'}


def check(ctx):
    return ctx.require('metr', r'Anthropic shared some of these findings in the December Risk Update, where they refer to some instances of this behavior as “whistle-swallowing', note='The term applies to some instances, not necessarily all label-gaming.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
