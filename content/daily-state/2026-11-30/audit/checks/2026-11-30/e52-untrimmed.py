import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-untrimmed', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Selune', 'quote': 'untrimmed at the top for cache reuse'}


def check(ctx):
    return ctx.require('iohk_charles', r'pinned rules come first and are never trimmed', r'same state always produces the same bytes, so the model.s cache reuses them')


if __name__ == '__main__':
    run_cli(CLAIM, check)
