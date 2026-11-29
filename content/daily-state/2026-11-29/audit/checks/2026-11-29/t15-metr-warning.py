import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-metr-warning', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR report request', 'quote': 'METR warned of a 1.3 to 3 times AI development speedup risk'}


def check(ctx):
    return ctx.require('uk', r'METR.s report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1\.3 to 3\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
