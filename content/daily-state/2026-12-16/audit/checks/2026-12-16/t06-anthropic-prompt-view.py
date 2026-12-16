import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-anthropic-prompt-view', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Moscow recruitment network', 'quote': 'Anthropic notes individual prompts looked like ordinary startup work'}


def check(ctx):
    return ctx.require('russia', r'When observed one prompt at a time, most of the operation’s activity on Claude would have seemed routine for a small software company', note='The source describes most prompts, not all.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
