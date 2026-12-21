import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-paper-merit', 'artifact': 'episode', 'type': 'opinion', 'story': 'Weight-space programming', 'quote': "Kuiye Ding's paper wins on substance"}


def check(ctx):
    return ctx.need('weight', ctx.find('weight', r'we evaluate WSP against GRPO under a matched protocol'), 'Subjective assessment of the paper.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
