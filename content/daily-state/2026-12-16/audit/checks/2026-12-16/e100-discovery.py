import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-discovery', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent scaling', 'quote': 'Parallelism speeds up discovery'}


def check(ctx):
    q = ctx.find('anthropic', r'At a team scaling factor of 0, adding an agent doesn’t help at all')
    return ctx.fail('anthropic', q, 'The claim omits the task-dependent scope of reported speedups.') if q else ctx.need('anthropic', None, 'Check scope of speedups.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
