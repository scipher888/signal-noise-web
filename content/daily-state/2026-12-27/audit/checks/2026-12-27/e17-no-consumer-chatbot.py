import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-no-consumer-chatbot', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia strategy', 'quote': 'not building a consumer chatbot to rival ChatGPT, Claude, Gemini, Grok, or Muse'}


def check(ctx):
    return ctx.require('nvidia2', r'Nvidia isn.t trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini, Grok, or Meta.s Muse head-on')


if __name__ == '__main__':
    run_cli(CLAIM, check)
