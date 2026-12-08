import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-internal-benchmarks', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Hono v5 release', 'quote': "Hono's internal benchmarks"}


def check(ctx):
    return ctx.require('honojs', r'internal Agent DX benchmarks by @honojs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
