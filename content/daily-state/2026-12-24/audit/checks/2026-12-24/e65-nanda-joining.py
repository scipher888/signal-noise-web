import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-nanda-joining', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': 'Neel Nanda, who plans to join METR'}


def check(ctx):
    return ctx.require('metr2', r'Neel Nanda, a former Google DeepMind AI researcher who plans to join METR')


if __name__ == '__main__':
    run_cli(CLAIM, check)
