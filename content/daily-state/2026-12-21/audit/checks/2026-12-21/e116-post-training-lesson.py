import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-post-training-lesson', 'artifact': 'episode', 'type': 'opinion', 'story': 'Weight-space programming', 'quote': 'it should sober up anyone hoping to skip gradient-based post-training'}


def check(ctx):
    return ctx.need('weight', ctx.find('weight', r'WSP functions as a format and termination repair rather than a substitute for GRPO'), 'Editorial recommendation; the comparison does not cover every gradient-free method.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
