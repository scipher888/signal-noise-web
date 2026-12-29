import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-post-likes', 'artifact': 'episode', 'type': 'number', 'story': 'Foldseek and Claude', 'quote': 'X posts from Choblin and LuminaBench topped sixteen thousand likes today'}


def check(ctx):
    a = ctx.find('choblin29', r'\b[\d,.]+\s*k?\s+likes\b')
    b = ctx.find('luminabench', r'\b[\d,.]+\s*k?\s+likes\b')
    return ctx.need('choblin29', a or b, 'Need dated counts and clarification of whether 16,000 is a combined or per-post threshold.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
