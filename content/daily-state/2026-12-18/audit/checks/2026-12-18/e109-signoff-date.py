import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-signoff-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Friday, December 18th'}


def check(ctx):
    return ctx.need('framing', None, 'The audit path supplies the scan date, but no source sentence gives the date with weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
