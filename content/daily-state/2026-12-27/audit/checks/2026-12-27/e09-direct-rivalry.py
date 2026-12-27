import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-direct-rivalry', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia strategy', 'quote': 'Nvidia will build frontier models rivaling OpenAI, Anthropic, and Google'}


def check(ctx):
    return ctx.support_or_contradict('nvidia2', r'Nvidia is trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini', r'Nvidia isn.t trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini', 'Direct general-purpose rivalry overstates the roadmap; Kalshi separately used that framing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
