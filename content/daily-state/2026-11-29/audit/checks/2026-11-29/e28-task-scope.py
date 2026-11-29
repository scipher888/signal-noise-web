import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-task-scope', 'artifact': 'episode', 'type': 'number', 'story': 'AISI monitor study', 'quote': 'across thirty routine software engineering and cloud administration tasks'}


def check(ctx):
    q = ctx.find('framing', r'across 30 software-engineering tasks')
    if q and ctx.absent('uk2', r'cloud administration') and ctx.absent('framing', r'cloud administration'): return ctx.fail('framing', q, 'The count is supported, but the stated cloud-administration characterization is an addition.')
    return ctx.require('framing', r'across 30 .*software.engineering.*cloud administration.*tasks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
