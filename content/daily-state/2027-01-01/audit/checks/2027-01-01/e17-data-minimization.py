import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-data-minimization', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'trimming unnecessary data collection'}


def check(ctx):
    return ctx.require('anthropicai', r'auditing our own data collection practices and removing anything we don.t need')


if __name__ == '__main__':
    run_cli(CLAIM, check)
