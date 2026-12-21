import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-premium-forecast', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI household spending', 'quote': 'until people expand their total monthly AI budget rather than splitting thirty dollars across logos, premium tiers remain niche'}


def check(ctx):
    return ctx.need('a16z', ctx.find('a16z', r'Grok has a bare 0\.2% of paying households'), 'Conditional market prediction; current sample figures do not decide it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
