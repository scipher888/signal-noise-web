import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-test-range', 'artifact': 'takeaways', 'type': 'number', 'story': 'Umber Finch fraud test', 'quote': 'December fifteenth through twenty-seventh'}


def check(ctx):
    return ctx.require('anthropic', r'The test ran in Claude Desktop from December 15 to 27\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
