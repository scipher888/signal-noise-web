import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-account-resale', 'artifact': 'episode', 'type': 'attribution', 'story': 'Umber Finch', 'quote': 'Anthropic cited bulk fake accounts resold to banned users and unsupported regions'}


def check(ctx):
    return ctx.require('anthropic', r'create fake accounts in bulk and resell them to people who.ve been banned or live in regions we don.t support')


if __name__ == '__main__':
    run_cli(CLAIM, check)
