import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-unpublished-proofs', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math synthesis', 'quote': 'some proofs remain unpublished statements'}


def check(ctx):
    return ctx.require('framing', r'(?:proofs remain unpublished|only statements.*(?:released|published))')


if __name__ == '__main__':
    run_cli(CLAIM, check)
