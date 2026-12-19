import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-simultaneous-modalities', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Live-1.2', 'quote': 'ChatGPT listens, speaks, and sees simultaneously'}


def check(ctx):
    return ctx.require('openai', r'Full-duplex video lets ChatGPT listen, speak, and see simultaneously')


if __name__ == '__main__':
    run_cli(CLAIM, check)
