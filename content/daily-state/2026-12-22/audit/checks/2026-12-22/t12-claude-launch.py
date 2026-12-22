import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-claude-launch', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic Claude', 'quote': 'Anthropic launched Claude Opus 5.6 and Sonnet 5.6'}


def check(ctx):
    return ctx.require('anthropic', r'We.re launching Opus 5\.6 and Sonnet 5\.6')


if __name__ == '__main__':
    run_cli(CLAIM, check)
