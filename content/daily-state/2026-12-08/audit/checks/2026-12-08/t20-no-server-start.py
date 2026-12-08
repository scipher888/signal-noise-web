import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't20-no-server-start', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Hono v5 release', 'quote': 'without starting a server'}


def check(ctx):
    return ctx.require('hono', r'With Hono CLI and the skill, the agent started a server in 0 of 15 runs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
