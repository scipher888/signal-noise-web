import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-rival-lead', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia pivot', 'quote': 'rivals will likely keep leading general chatbots'}


def check(ctx):
    return ctx.require('nvidia', r'The language push runs through a coalition, not a consumer chatbot', r'frontier general purpose model,.*Huang said — OpenAI, Anthropic, Gemini and Grok, he expects, will stay ahead there', note='Huang predicts leadership in general-purpose models.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
