import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-four-actions', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic privacy', 'quote': 'Patil pledged four actions'}


def check(ctx):
    return ctx.require('anthropicai', r'publish a set of principles', r'auditing all our vendor relationships.*report any findings', r'auditing our own data collection practices and removing anything we don.t need', r'increasing our staffing and infrastructure investments')


if __name__ == '__main__':
    run_cli(CLAIM, check)
