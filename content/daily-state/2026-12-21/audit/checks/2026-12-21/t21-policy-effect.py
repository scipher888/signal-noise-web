import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't21-policy-effect', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic pretraining policy', 'quote': 'the policy curbs dangerous compute multipliers'}


def check(ctx):
    q = ctx.find('anthropic', r'harder to control the proliferation of algorithmic improvements, or compute multipliers')
    return ctx.need('anthropic', q, 'The company describes a rationale for the policy, not an observed reduction in compute multipliers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
