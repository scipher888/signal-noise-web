import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-sunday-confirmation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'Addy Osmani confirmed on Sunday that the company turned off a hidden device-check test in Claude Desktop'}


def check(ctx):
    return ctx.require('claude', r'Anthropic has switched off a hidden check in Claude Desktop', r'Addy Osmani, who works on Claude Code at the company, confirmed it on X on Sunday', r'This was a test on some Claude Desktop accounts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
