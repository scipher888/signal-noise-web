import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-okta-building', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic Authorization', 'quote': 'Okta is adding support'}


def check(ctx):
    return ctx.require('anthropic', r'Okta is building support', note='In development, not already available.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
