import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-methodology-verdict', 'artifact': 'episode', 'type': 'opinion', 'story': 'Silent Earth', 'quote': 'the methodological caveats carry more weight than the victory lap'}


def check(ctx):
    return ctx.need(None, None, 'Editorial weighting of caveats and praise.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
