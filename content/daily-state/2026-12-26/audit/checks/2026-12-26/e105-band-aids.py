import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-band-aids', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude protein data', 'quote': 'Advising users to prune self-made prompt rules puts Band-Aids on an engineering defect'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about the proposed response.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
