import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't21-neighboring-server-kills', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Hono v5 release', 'quote': 'eliminated neighboring server kills across 84 runs'}


def check(ctx):
    return ctx.require('hono', r'Without Hono CLI, 24 of 44 runs stopped the dev servers of other projects on the machine', r'With Hono CLI, it was 0 of 84 runs', note='Zero observed in the tested runs, not a universal guarantee.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
