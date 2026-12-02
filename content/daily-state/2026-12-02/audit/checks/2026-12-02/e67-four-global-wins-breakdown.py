import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-four-global-wins-breakdown', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ergo', 'quote': 'Globally, its four wins over rivals rely on three internal Amazon benchmarks plus FrontierSWE v2 at thirty-one point five percent'}


def check(ctx):
    q = ctx.find('amazon', r'Among all open weight models we compared, it ranks first on four of those seven benchmarks')
    return ctx.need('amazon', q, 'AWS states four wins in its comparison set but does not identify the winning rows or give the FrontierSWE v2 score in this snapshot. It does not establish a universal global ranking.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
