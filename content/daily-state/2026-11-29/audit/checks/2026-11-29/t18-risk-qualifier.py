import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-risk-qualifier', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR report request', 'quote': 'AI development speedup risk'}


def check(ctx):
    return ctx.require('uk', r'substantial risk that AI development at Anthropic could speed up further')


if __name__ == '__main__':
    run_cli(CLAIM, check)
