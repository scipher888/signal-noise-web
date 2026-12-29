import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e137-benchmark-leadership', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI leadership', 'quote': 'AI leadership is no longer decided only by benchmark scores'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about the criteria for leadership.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
