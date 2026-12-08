import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-replication-status', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Hono v5 release', 'quote': 'not independently replicated'}


def check(ctx):
    return ctx.require('honojs', r'internal Agent DX benchmarks by @honojs; not independently replicated')


if __name__ == '__main__':
    run_cli(CLAIM, check)
