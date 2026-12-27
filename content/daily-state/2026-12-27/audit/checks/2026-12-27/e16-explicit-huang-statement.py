import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-explicit-huang-statement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia strategy', 'quote': 'Huang explicitly said Nvidia is not building a consumer chatbot to rival ChatGPT, Claude, Gemini, Grok, or Muse'}


def check(ctx):
    q = ctx.find('nvidia2', r'Nvidia isn.t trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini, Grok, or Meta.s Muse head-on')
    return ctx.fail('nvidia2', q, 'This is Copes’s narration, not an explicit Huang statement naming all five products.') if q else ctx.need('nvidia2', None, 'Find an explicit Huang statement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
