import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-passed-test-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Hono v5 release', 'quote': 'passed all 15 test runs without starting a server'}


def check(ctx):
    return ctx.require('hono', r'With Hono CLI and the skill, the agent started a server in 0 of 15 runs, and all runs passed', note='The tested configuration included the skill.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
