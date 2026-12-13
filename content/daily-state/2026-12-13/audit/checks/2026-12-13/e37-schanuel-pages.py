import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-schanuel-pages', 'artifact': 'episode', 'type': 'number', 'story': 'AI math manuscripts', 'quote': 'twenty-one-page Schanuel preprint'}


def check(ctx):
    return ctx.require('hn', r'its paper is relatively short, 21 pages', r'github\.com/openai/math/blob/main/preprints/Schanuels')


if __name__ == '__main__':
    run_cli(CLAIM, check)
