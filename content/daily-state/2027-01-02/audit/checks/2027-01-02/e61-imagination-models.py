import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-imagination-models', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Willison review', 'quote': 'recent imagination-class releases like Claude Opus five point six, GPT six point three Astra, and Gemini four Neon'}


def check(ctx):
    return ctx.require('simonw', r'Claude Opus 5\.6 from Anthropic \(December 21st\)', r'GPT-6\.3 Astra from OpenAI \(December 11th\)', r'Gemini 4 Neon from Google \(November 18th\)', r'I.ve started to think of these as imagination-class models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
