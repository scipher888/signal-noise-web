import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-former-colleague', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': 'former colleague Jon Barron'}


def check(ctx):
    return ctx.require('jeffdean', r'my former colleague @jon_barron')


if __name__ == '__main__':
    run_cli(CLAIM, check)
