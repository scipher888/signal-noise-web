import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-pirated-book-settlement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'Anthropic paid one point five billion dollars to settle pirated-book claims'}


def check(ctx):
    return ctx.require('ric_rtp', r'But Anthropic isn\x27t walking in with clean hands either', r'It paid \$1\.5 billion to settle claims that it trained Claude on pirated books')


if __name__ == '__main__':
    run_cli(CLAIM, check)
