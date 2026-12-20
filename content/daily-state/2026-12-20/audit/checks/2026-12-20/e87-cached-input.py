import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-cached-input', 'artifact': 'episode', 'type': 'qualifier', 'story': 'API costs and quotas', 'quote': 'assuming ninety-five percent caching'}


def check(ctx):
    return ctx.require('claude2', r'blended estimate at this model.s typical traffic mix \(95\.2% cached input\)', note='95% is rounded and refers to cached input, not all tokens.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
