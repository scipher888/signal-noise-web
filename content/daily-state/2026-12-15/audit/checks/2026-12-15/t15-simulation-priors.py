import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-simulation-priors', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Silent Earth benchmark', 'quote': 'simulation priors in other models could suppress initiative'}


def check(ctx):
    return ctx.require('silent', r'DeepSeek immediately tagged 2027 as a simulation in private CoT without testing, and MiniMax wondered the same', r'Priors about whether a future date can be real can suppress autonomous initiative independently of a model.s underlying agency')


if __name__ == '__main__':
    run_cli(CLAIM, check)
