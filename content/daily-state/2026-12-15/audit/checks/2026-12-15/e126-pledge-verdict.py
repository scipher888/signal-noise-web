import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-pledge-verdict', 'artifact': 'episode', 'type': 'opinion', 'story': 'Human Understanding', 'quote': 'the structural counterpressures outweigh the pledge'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about the strength of the pledge.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
