import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-cost-percent', 'artifact': 'takeaways', 'type': 'number', 'story': 'Gemini Helium launch', 'quote': 'roughly 32 percent'}


def check(ctx):
    return ctx.require('artificialanlys', r'at ~32% of Opus.s Cost per Task')


if __name__ == '__main__':
    run_cli(CLAIM, check)
