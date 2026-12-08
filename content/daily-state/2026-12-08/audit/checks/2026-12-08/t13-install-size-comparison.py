import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-install-size-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Hono v5 release', 'quote': 'Hono v5 cut its install size by 46 percent'}


def check(ctx):
    return ctx.require('hono', r'The hono package is about half the size of v4', r'Install size\s+1\.32 MB\s+0\.71 MB\s+-46%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
