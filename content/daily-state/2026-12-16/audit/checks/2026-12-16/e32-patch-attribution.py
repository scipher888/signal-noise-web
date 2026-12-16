import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-patch-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Adaptive exploits', 'quote': 'patched by F5 in versions 1.31.9 and 1.30.7'}


def check(ctx):
    return ctx.require('dynamic', r'F5 released fixes for NGINX Open Source in versions 1\.31\.9 and 1\.30\.7')


if __name__ == '__main__':
    run_cli(CLAIM, check)
