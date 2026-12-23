import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-toolmakers-tollbooths', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude science backlash', 'quote': 'the split is real, and the hinge is whether AI labs act as toolmakers or tollbooths'}


def check(ctx):
    return ctx.need(None, None, 'Editorial framing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
