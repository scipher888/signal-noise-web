import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-vendor-audit', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'auditing vendors and sharing findings'}


def check(ctx):
    return ctx.require('anthropicai', r'auditing all our vendor relationships right now, and will report any findings')


if __name__ == '__main__':
    run_cli(CLAIM, check)
