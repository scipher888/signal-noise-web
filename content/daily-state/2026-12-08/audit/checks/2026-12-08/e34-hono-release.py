import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-hono-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Hono release', 'quote': 'On December 8th, the Hono team released version five as an explicit agent-first framework'}


def check(ctx):
    return ctx.require('hono', r'yusukebe\s+released this\s+08 Dec', r'Hono v5\.0\.0 is now available', r'the first agent-first Hono')


if __name__ == '__main__':
    run_cli(CLAIM, check)
