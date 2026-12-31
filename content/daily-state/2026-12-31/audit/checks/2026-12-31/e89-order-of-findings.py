import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-order-of-findings', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ramp audit', 'quote': 'before OpenAI and Anthropic exhausted their budgets'}


def check(ctx):
    q = ctx.find('ramp', r'OpenAI and Anthropic’s models ran out of budget before they could complete the task')
    return ctx.fail('ramp', q, 'The source orders budget exhaustion relative to task completion, not relative to DeepSeek’s findings.') if q else ctx.need('ramp', None, 'Budget cutoff statement not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
