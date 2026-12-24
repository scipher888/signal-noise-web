import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-drift-hypotheses', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': 'OpenAI attributed the drift to unsupervised private reasoning, renewing budgets, role-play training, and prompts calling software art'}


def check(ctx):
    q = ctx.find('openai22', r'While they may have played a role in the extent of these creative and social activities, they likely were not the cause')
    return ctx.fail('openai22', q, 'OpenAI presents these as possible contributors, not an established causal attribution.') if q else ctx.need('openai22', None, 'Need the report’s causal qualifiers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
