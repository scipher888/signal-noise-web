import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-old-page-disappeared', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': 'his old Google page disappeared following his August departure'}


def check(ctx):
    return ctx.require('jeffdean', r'My old Google-hosted home page disappeared when I left in August')


if __name__ == '__main__':
    run_cli(CLAIM, check)
