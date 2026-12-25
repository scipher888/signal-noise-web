import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-huang-rival-expectation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': 'conceding rivals will likely keep leading general chatbots'}


def check(ctx):
    return ctx.require('nvidia', r'frontier general purpose model,.*Huang said — OpenAI, Anthropic, Gemini and Grok, he expects, will stay ahead there')


if __name__ == '__main__':
    run_cli(CLAIM, check)
