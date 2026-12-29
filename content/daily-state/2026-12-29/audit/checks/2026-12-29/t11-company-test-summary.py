import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-company-test-summary', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Umber Finch fraud test', 'quote': 'Anthropic disclosed its Umber Finch fraud test ran December fifteenth through twenty-seventh on under ten percent of Free, Pro, Max, and Ultra desktop accounts without reading chats'}


def check(ctx):
    return ctx.require('anthropic', r'Having this file on your computer does not mean that the device check ran', r'If I see a file named Umber Finch', r'fraud prevention test we ran', r'The test ran in Claude Desktop from December 15 to 27 and reached fewer than 10% of Free, Pro, Max,? and Ultra accounts using the app', r'The test did not read your chats', note='All scope and privacy claims are company-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
