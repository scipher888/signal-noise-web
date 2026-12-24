import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-nanda-background', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': 'Former DeepMind researcher Neel Nanda'}


def check(ctx):
    return ctx.require('metr2', r'Neel Nanda, a former Google DeepMind AI researcher')


if __name__ == '__main__':
    run_cli(CLAIM, check)
