import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-verifies-and-scopes', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic Authorization', 'quote': 'which verifies the platform and hands back a scoped access token'}


def check(ctx):
    return ctx.require('anthropic', r'checks that it came from a trusted platform and returns an access token', r'access is scoped to the agent.s permissions')


if __name__ == '__main__':
    run_cli(CLAIM, check)
