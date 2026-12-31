import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-briefing-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': 'Thursday, December thirty-first, twenty twenty-six'}


def check(ctx):
    return ctx.need('framing', None, 'The snapshot URL dates the scan but the source text does not establish the briefing date and weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
