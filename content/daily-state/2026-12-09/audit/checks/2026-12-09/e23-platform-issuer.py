import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-platform-issuer', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic Authorization', 'quote': 'issued by the agent platform'}


def check(ctx):
    return ctx.require('anthropic', r'Agent platforms issue WAGs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
