import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-hardening-preference', 'artifact': 'episode', 'type': 'comparison', 'story': 'Federal AI agency', 'quote': 'pouring energy into hardening power grids, financial networks, and software defenses beats trying to ration weights by decree'}


def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'improving our critical infra'), 'The source advocates hardening; it does not establish comparative effectiveness for these sectors.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
