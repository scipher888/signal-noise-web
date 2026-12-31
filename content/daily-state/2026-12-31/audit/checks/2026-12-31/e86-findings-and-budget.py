import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-findings-and-budget', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ramp audit', 'quote': "Ramp's article reports DeepSeek found three times as many potential flaws plus more high-severity issues before OpenAI and Anthropic exhausted their budgets"}


def check(ctx):
    q = ctx.find('ramp', r'OpenAI and Anthropic’s models ran out of budget before they could complete the task')
    return ctx.fail('ramp', q, 'The budget cutoff precedes the competitors’ completion; Ramp does not establish that DeepSeek reached its totals before that cutoff.') if q else ctx.need('ramp', None, 'Budget timing not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
