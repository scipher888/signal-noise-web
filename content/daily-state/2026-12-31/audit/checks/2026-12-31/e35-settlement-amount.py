import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-settlement-amount', 'artifact': 'episode', 'type': 'number', 'story': 'Grok distillation', 'quote': 'one point five billion dollars to settle pirated-book claims'}


def check(ctx):
    return ctx.require('ric_rtp', r'paid \$1\.5 billion to settle claims that it trained Claude on pirated books')


if __name__ == '__main__':
    run_cli(CLAIM, check)
