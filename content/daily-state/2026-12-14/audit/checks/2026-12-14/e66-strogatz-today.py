import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-strogatz-today', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': 'Steven Strogatz sparked discussion today by asking whether AI labs are glimpsing a grand unifying synthesis'}


def check(ctx):
    return ctx.require('mtslive', r'Steven Strogatz says.*may suggest.*grand unifying synthesis', r'(?:sparked discussion today|discussion on December 14)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
