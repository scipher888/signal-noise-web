import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-parallel-restraint', 'artifact': 'episode', 'type': 'comparison', 'story': 'CellGemma', 'quote': 'Google DeepMind used a parallel lesson in restraint for biology'}


def check(ctx):
    q = ctx.find('deepmind', r'CellGemma is a lightweight, open model built by Google DeepMind')
    return ctx.need('deepmind', q, 'The parallel with PocketRL is an editorial analogy, not a stated design relationship.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
