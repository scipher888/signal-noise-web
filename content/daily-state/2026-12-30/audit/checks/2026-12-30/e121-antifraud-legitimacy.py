import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-antifraud-legitimacy', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic telemetry and retention', 'quote': 'Anti-fraud defense is legitimate'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Preventing fraud is important'), 'Normative judgment distinct from evaluating this test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
