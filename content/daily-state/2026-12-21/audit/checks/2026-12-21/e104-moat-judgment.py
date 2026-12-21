import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-moat-judgment', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeClaude backlash', 'quote': 'Restricting public pretraining queries while continuing internal frontier development turns safety into moat-building by another name'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'continue to use its own frontier models to build more advanced artificial intelligence'), 'Interpretation of the policy, not an established motive or effect.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
