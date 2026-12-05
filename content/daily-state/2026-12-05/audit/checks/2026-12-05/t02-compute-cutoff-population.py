import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-compute-cutoff-population', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic model scaling', 'quote': 'most frontier Claude models this year used under 1e26 FLOPs'}


def check(ctx):
    q = ctx.find('anthropic', r'most of the Claude models Anthropic released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs')
    return ctx.fail('anthropic', q, 'The threshold matches, but the denominator does not.') if q else ctx.need('anthropic', None, 'Verify threshold and denominator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
