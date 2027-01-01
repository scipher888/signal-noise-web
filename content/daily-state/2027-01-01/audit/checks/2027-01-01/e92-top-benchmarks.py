import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-top-benchmarks', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok five', 'quote': 'top marks on rocket control, Tesla firmware, and FrontierRSI'}


def check(ctx):
    q = ctx.find('spacexsi2', r'Grok 5 takes #1 on FrontierRSI')
    if not q:
        return ctx.need('spacexsi2', None, 'Verify FrontierRSI rank.')
    return ctx.require('spacexsi', r'scored the highest of the frontier models we tested, saturating the GNC test suite', r'Grok 5 sets a new record on TeslaBench', note=q + ' GNC and TeslaBench are vendor-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
