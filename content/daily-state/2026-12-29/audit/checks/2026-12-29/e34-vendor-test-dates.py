import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-vendor-test-dates', 'artifact': 'episode', 'type': 'attribution', 'story': 'Umber Finch', 'quote': 'Anthropic says the fraud-prevention test ran December fifteenth through twenty-seventh'}


def check(ctx):
    return ctx.require('anthropic', r'fraud prevention test we ran', r'The test ran in Claude Desktop from December 15 to 27\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
