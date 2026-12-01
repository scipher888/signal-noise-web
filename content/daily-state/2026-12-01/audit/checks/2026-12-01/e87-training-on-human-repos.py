import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-training-on-human-repos', 'artifact': 'episode', 'type': 'attribution', 'story': 'Truss', 'quote': 'models trained on human repositories'}


def check(ctx):
    return ctx.require('btaylor2', r'models learned to code from human-written repos, so human ergonomics are baked into the weights', note='This is a commenter’s assertion, not an independent description of the training data.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
