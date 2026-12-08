import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-cli-server-starts', 'artifact': 'episode', 'type': 'number', 'story': 'Hono release', 'quote': "With Hono's direct CLI, zero of fifteen started a server"}


def check(ctx):
    return ctx.require('hono', r'With Hono CLI and the skill, the agent started a server in 0 of 15 runs', note='The tested configuration included the skill.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
