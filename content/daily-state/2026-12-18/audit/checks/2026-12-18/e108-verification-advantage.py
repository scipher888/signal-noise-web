import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-verification-advantage', 'artifact': 'episode', 'type': 'opinion', 'story': 'Closing takeaway', 'quote': 'the advantage in AI is shifting from generating impressive scores in a lab to surviving messy verification in the real world'}


def check(ctx):
    return ctx.need(None, None, 'Cross-story editorial thesis, not a measured trend.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
