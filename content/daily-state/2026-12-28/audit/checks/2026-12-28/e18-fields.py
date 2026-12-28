import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-fields', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Desktop device check', 'quote': 'one hundred thirty-six fields'}


def check(ctx):
    return ctx.require('claude', r'produced a report with 136 fields')


if __name__ == '__main__':
    run_cli(CLAIM, check)
