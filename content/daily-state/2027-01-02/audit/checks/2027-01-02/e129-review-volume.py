import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e129-review-volume', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Willison review commentary', 'quote': 'labs struggle to review what ships at thirty thousand changes a day'}


def check(ctx):
    q = ctx.find('simonw', r'Anthropic team were merging over 30,000 code changes per day')
    return ctx.fail('simonw', q, 'A reported merge rate at one company is not a shipping rate or measured review difficulty across labs.') if q else ctx.need('simonw', q, 'Find evidence on review capacity and shipping rates.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
