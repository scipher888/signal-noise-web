import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-single-cause', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': 'rarely isolates single root causes'}


def check(ctx):
    return ctx.require('metr', r'Anthropic rarely found a clear “root cause”', r'Across five case studies, Anthropic never confidently pinned.*to a particular “root cause”')


if __name__ == '__main__':
    run_cli(CLAIM, check)
