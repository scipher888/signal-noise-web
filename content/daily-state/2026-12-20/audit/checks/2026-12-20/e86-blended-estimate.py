import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-blended-estimate', 'artifact': 'episode', 'type': 'number', 'story': 'API costs and quotas', 'quote': 'under a penny blended assuming ninety-five percent caching'}


def check(ctx):
    return ctx.require('claude2', r'Real cost\$0\.0094', r'The real cost estimate uses 4\.1% new input, 95\.2% cached input and 0\.72% output', note='Under one cent per million at the provider’s modeled mix; 95.2% rounds to 95%.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
