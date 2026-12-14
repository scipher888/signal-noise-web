import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-skeptics-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Tracebit game traps', 'quote': 'the skeptics have the stronger long-term argument'}


def check(ctx):
    return ctx.need(None, None, 'Long-term assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
