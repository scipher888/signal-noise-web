import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-workflow-package-analogy', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Shared Work', 'quote': 'Whether inside a five-person workflow or a compiled package'}


def check(ctx):
    q = ctx.find('btaylor', r'The atomic unit of a Truss package is a contract')
    return ctx.need('btaylor', q, 'The package is sourced, but the analogy and the particular workflow size are not established as a paired example.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
