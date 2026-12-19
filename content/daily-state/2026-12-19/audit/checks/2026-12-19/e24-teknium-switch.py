import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-teknium-switch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': "On X, Nous Research co-founder Teknium switched to OpenAI's GPT-6.3 Astra"}


def check(ctx):
    return ctx.require('teknium', r'@Teknium: I officially use @OpenAI.s astra 6\.3 as my primary model now', r'After at least a year of Claude being my one and only', r'Nous Research co-founder')


if __name__ == '__main__':
    run_cli(CLAIM, check)
