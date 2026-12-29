import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-compute-flywheel-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia rumor', 'quote': "shipping capable open weights across specialized domains expands total compute demand, feeding Nvidia's silicon flywheel regardless of whether any single secret model drops in February"}


def check(ctx):
    return ctx.need('kcapitalx', ctx.find('kcapitalx', r'Enterprises generate recurring compute demand through inference and fine-tuning'), 'The source offers a hypothesis, not evidence of the net causal effect.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
