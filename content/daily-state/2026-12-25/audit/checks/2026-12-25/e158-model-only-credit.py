import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e158-model-only-credit', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'signed only by a model'}


def check(ctx):
    return ctx.require('anthropic', r'signed a corpus of decades-old open-problem claims entirely to a model', r'with no human author on the commit', note='Checks stated credit, not a technical commit signature.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
