import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-bobopig-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'anti-tamper developer Bobopig'}


def check(ctx):
    return ctx.require('bobopig57', r'Independent game/anti-tamper developer', r'I ship games and build anti-reverse-engineering tools')


if __name__ == '__main__':
    run_cli(CLAIM, check)
