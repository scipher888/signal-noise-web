import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e129-history-generalization', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math synthesis', 'quote': 'major leaps in math and physics have historically arrived when seemingly unrelated tools suddenly point to the same structure'}


def check(ctx):
    return ctx.need('mtslive', ctx.find('mtslive', r'grand unifying synthesis'), 'The post describes a hypothesis, not evidence for the broad historical generalization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
