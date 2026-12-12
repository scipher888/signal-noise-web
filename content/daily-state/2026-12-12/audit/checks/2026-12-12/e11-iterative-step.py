import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-iterative-step', 'artifact': 'episode', 'type': 'opinion', 'story': 'Astra launch', 'quote': 'On raw intelligence, Astra is an iterative step rather than a leap'}


def check(ctx):
    return ctx.need('gpt2', ctx.find('gpt2', r'gains 2 points over GPT-6\.2 Astra to 64'), 'Whether the gain counts as a leap is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
