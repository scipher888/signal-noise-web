import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-defakto-support', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic Authorization', 'quote': 'identity provider Defakto supports it today'}


def check(ctx):
    return ctx.require('anthropic', r'Defakto, an agentic IdP, supports WAG today', note='Partner support as reported by Anthropic.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
