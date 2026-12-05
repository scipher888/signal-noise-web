import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-anthropic-report', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic model scaling', 'quote': 'Anthropic reported that most frontier Claude models this year used under 1e26 FLOPs'}


def check(ctx):
    q = ctx.find('anthropic', r'most of the Claude models Anthropic released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs')
    return ctx.fail('anthropic', q, 'Anthropic reported most releases overall, including some frontier-pushing models, not most of the frontier subset.') if q else ctx.need('anthropic', None, 'Verify the attribution and population together.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
