import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-holton-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'security researcher Clark Holton at Mooth'}


def check(ctx):
    return ctx.require('chatgpt', r'Clark Holton\s*Follow @Mooth1119', r'Follow @Mooth1119 for new security research')


if __name__ == '__main__':
    run_cli(CLAIM, check)
