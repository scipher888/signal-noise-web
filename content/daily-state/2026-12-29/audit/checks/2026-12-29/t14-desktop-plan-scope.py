import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-desktop-plan-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Umber Finch fraud test', 'quote': 'Free, Pro, Max, and Ultra desktop accounts'}


def check(ctx):
    return ctx.require('anthropic', r'The test ran in Claude Desktop.*fewer than 10% of Free, Pro, Max,? and Ultra accounts using the app')


if __name__ == '__main__':
    run_cli(CLAIM, check)
