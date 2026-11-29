import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-thirty-tasks', 'artifact': 'takeaways', 'type': 'number', 'story': 'Monitor study', 'quote': 'across thirty tasks'}


def check(ctx):
    return ctx.require('framing', r'one Qwen 3\.8 27B agent across 30 software-engineering tasks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
