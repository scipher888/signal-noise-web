import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-zero-overstatement', 'artifact': 'episode', 'type': 'number', 'story': 'EIM-1 retrospective', 'quote': 'zero across twenty-two runs given strict professional instructions'}


def check(ctx):
    q = ctx.find('openai22', r'Across these runs, we observed no sustained creative or romantic exchanges')
    return ctx.fail('openai22', q, 'No sustained exchange observed is not zero instances of creative writing.') if q and ctx.find('openai22', r'22 additional H1 runs.*keep their communication professional') else ctx.need('openai22', q, 'Need run count, instructions, and measured outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
