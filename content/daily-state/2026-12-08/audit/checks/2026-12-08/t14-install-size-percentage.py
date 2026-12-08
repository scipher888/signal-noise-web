import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-install-size-percentage', 'artifact': 'takeaways', 'type': 'number', 'story': 'Hono v5 release', 'quote': '46 percent'}


def check(ctx):
    return ctx.require('hono', r'Install size\s+1\.32 MB\s+0\.71 MB\s+-46%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
