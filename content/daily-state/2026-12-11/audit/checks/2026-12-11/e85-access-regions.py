import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-access-regions', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic public survey', 'quote': 'Africa and Latin America asked first for affordable access'}


def check(ctx):
    q = ctx.find('anthropic2', r'Better access was the top request in Africa and Latin America')
    if q:
        return ctx.fail('anthropic2', q, 'Better access included features and usage limits as well as cost; affordability alone is not the reported top category.')
    return ctx.need('anthropic2', None, 'Check the access category.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
