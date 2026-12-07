import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-delay-and-experiment', 'artifact': 'episode', 'type': 'attribution', 'story': 'Frontier AI regulation', 'quote': 'Anthropic delayed its next pretraining run by at least six weeks and announced it will test a fourteen-day capabilities waiting period on new frontier models'}


def check(ctx):
    return ctx.require('anthropic', r'delayed the pretraining of our next model by at least six weeks', r'Anthropic will adopt, as an experiment, a short waiting period', r'For the first 14 days after training each model that advances the frontier of capabilities, we will not apply that model to research aimed at improving the capabilities of future AI models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
