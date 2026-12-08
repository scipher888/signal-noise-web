import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't22-server-kill-run-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Hono v5 release', 'quote': '84 runs'}


def check(ctx):
    return ctx.require('hono', r'With Hono CLI, it was 0 of 84 runs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
