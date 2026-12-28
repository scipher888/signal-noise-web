import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-disabled', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'Anthropic disabled a hidden Claude Desktop device check'}


def check(ctx):
    return ctx.require('claude', r'Anthropic has switched off a hidden check in Claude Desktop')


if __name__ == '__main__':
    run_cli(CLAIM, check)
