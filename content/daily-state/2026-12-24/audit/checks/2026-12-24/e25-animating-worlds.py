import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-animating-worlds', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Ada showcase', 'quote': 'OpenAI published Animating worlds'}


def check(ctx):
    return ctx.require('openai', r'Animating worlds\s*\|\s*OpenAI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
