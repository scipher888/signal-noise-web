import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-exception-qualifiers', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic retention terms', 'quote': 'eligible internal enterprise uses and Enterprise Frontier Safeguards keep zero-retention exceptions'}


def check(ctx):
    return ctx.support_or_contradict('anthropic2', r'Enterprise Frontier Safeguards (?:retain|keep) zero data retention', r'Enterprise Frontier Safeguards can be compatible with zero data retention', 'Gilbert reports eligible internal-use exceptions but describes Frontier Safeguards as potentially compatible.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
