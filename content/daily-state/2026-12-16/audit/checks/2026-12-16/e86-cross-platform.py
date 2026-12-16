import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-cross-platform', 'artifact': 'episode', 'type': 'opinion', 'story': 'Moscow recruitment', 'quote': 'stopping organized abuse takes cross-platform intelligence, not expecting a model to infer trafficking from an isolated coding request'}


def check(ctx):
    return ctx.need('russia', ctx.find('russia', r'Countering them effectively will take continued collaboration'), 'Policy judgment extends beyond the documented incident.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
