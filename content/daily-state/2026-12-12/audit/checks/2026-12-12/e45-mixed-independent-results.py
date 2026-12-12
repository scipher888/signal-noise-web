import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-mixed-independent-results', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Persistent mode', 'quote': 'Persistent mode also delivered mixed results in early independent runs'}


def check(ctx):
    return ctx.require('gpt2', r'Codex with GPT-6\.3 Astra scores 48 in persistent reasoning, up 3 points from max', r'scores 79% in persistent reasoning, 4 points below max', r'don.t test the mode.s longest runs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
