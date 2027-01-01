import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-aa-trailing-models', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok five', 'quote': 'behind only Anthropic and OpenAI models'}


def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 scores 60.*behind only Anthropic and OpenAI models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
