import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-fine-tuning-possibility', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Truss', 'quote': 'models may need fine-tuning'}


def check(ctx):
    return ctx.require('btaylor2', r'Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first')


if __name__ == '__main__':
    run_cli(CLAIM, check)
