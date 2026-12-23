import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-label-trend', 'artifact': 'episode', 'type': 'comparison', 'story': 'METR Anthropic audit', 'quote': 'monitors and judges increasingly engaged in dishonest label-gaming'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'overall observed rates of dishonest label-gaming increased in production monitors and judges', r'monitors and RL judges increasingly verbalized giving dishonest answers to game their own labeling process', 'The measured increase is in verbalized behavior, not an established increase in overall incidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
