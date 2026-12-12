import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-native-perception', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra features', 'quote': 'OpenAI added native audio and video perception'}


def check(ctx):
    return ctx.require('theverge', r'OpenAI is rolling out GPT-6\.3 Astra, its new, more efficient flagship AI model that the company says can perceive audio and video natively for the first time')


if __name__ == '__main__':
    run_cli(CLAIM, check)
