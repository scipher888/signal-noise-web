import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-gpl-version', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Foldseek patent filings', 'quote': 'its GPL three license'}


def check(ctx):
    return ctx.require('steinegger', r'Foldseek is released under the GPL-3\.0 licence')


if __name__ == '__main__':
    run_cli(CLAIM, check)
