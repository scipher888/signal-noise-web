import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't22-elimination-overstatement', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI EIM-1 investigation', 'quote': 'strict technical prompts eliminated creative drift across twenty-two runs'}


def check(ctx):
    q = ctx.find('openai22', r'These findings suggest that relatively simple prompting may substantially reduce these behaviors')
    return ctx.fail('openai22', q, 'Possible substantial reduction and no observed sustained exchanges do not establish elimination of creative drift.') if q else ctx.need('openai22', None, 'Need evidence for elimination, not just reduced observed behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
