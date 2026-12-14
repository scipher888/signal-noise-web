import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e128-headline-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI math synthesis', 'quote': 'Until outside mathematicians inspect the full proofs and verify that the formal definitions match real mathematical intent, the headlines stay ahead of the peer-reviewed facts'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'underlying AI proof claims have not completed traditional peer review'), 'Whether coverage is ahead of the evidence requires editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
