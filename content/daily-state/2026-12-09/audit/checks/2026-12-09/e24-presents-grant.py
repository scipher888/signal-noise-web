import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-presents-grant', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic Authorization', 'quote': "The agent presents its grant to a service's authorization server"}


def check(ctx):
    return ctx.require('anthropic', r'The agent presents it to a system.s authorization server')


if __name__ == '__main__':
    run_cli(CLAIM, check)
