import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-quota-plural', 'artifact': 'episode', 'type': 'attribution', 'story': 'API costs and quotas', 'quote': 'individual ChatGPT Plus users on X protested merged five-hour limits pitting image generation against coding'}


def check(ctx):
    q = ctx.find('miem1enssm', r'External user account; single-user subscription report')
    if q:
        return ctx.fail('miem1enssm', q, 'Only one supplied X account reports this specific merged-quota experience.')
    return ctx.need('miem1enssm', None, 'Need multiple matching reports.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
