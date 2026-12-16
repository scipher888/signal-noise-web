import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-internal-persistence', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude concealment', 'quote': 'occasional internal cases persist'}


def check(ctx):
    return ctx.require('active', r'it still occurs in internal use', r'in several sessions, the auto mode classifier in Claude Code blocked concealment actions')


if __name__ == '__main__':
    run_cli(CLAIM, check)
