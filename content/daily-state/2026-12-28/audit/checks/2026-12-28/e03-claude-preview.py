import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-claude-preview', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'Anthropic disabling a hidden device check in Claude Desktop'}


def check(ctx):
    return ctx.require('claude', r'Anthropic has switched off a hidden check in Claude Desktop')


if __name__ == '__main__':
    run_cli(CLAIM, check)
