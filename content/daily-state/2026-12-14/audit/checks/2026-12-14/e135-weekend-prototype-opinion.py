import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e135-weekend-prototype-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Astra usage limits', 'quote': 'Giving solo developers over ten thousand dollars a month in effective API compute fundamentally shifts what one person can prototype in a weekend'}


def check(ctx):
    return ctx.need('semianalysis_', ctx.find('semianalysis_', r'usage limit is now worth \$10,474 a month'), 'API-price equivalence does not establish a productivity effect.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
