import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-flat-null', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MIT–Anthropic trial', 'quote': 'on finished output, the trial posted a flat null result'}


def check(ctx):
    q = ctx.find('anthropic', r'didn.t submit or post significantly more papers')
    if q:
        return ctx.fail('anthropic', q, 'The result was a lack of a statistically significant increase on measured outcomes, not proof of a flat effect on finished output.')
    return ctx.need('anthropic', None, 'Verify the outcome definition and statistical qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
