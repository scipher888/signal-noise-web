import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-self-review-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Four-state lawsuit', 'quote': 'companies grading their own homework invites justified skepticism'}


def check(ctx):
    return ctx.need(None, None, 'Opinion about credibility.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
