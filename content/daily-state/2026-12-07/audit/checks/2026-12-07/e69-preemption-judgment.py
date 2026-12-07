import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-preemption-judgment', 'artifact': 'episode', 'type': 'opinion', 'story': 'Frontier AI regulation', 'quote': 'overly broad preemption'}


def check(ctx):
    return ctx.need('darioamodei', ctx.find('darioamodei', r'the text was too broad on preemption'), 'Amodei expressed this judgment; its merits are not decidable by string matching.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
