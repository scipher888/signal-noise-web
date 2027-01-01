import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-vendor-top-marks', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok five', 'quote': 'SpaceX also claimed top marks on rocket control, Tesla firmware, and FrontierRSI'}


def check(ctx):
    q = ctx.find('spacexsi2', r'SpaceXSI and Musk emphasized.*claiming #1 performance on frontier-rsi\.org')
    if not q:
        return ctx.need('spacexsi2', None, 'Verify the FrontierRSI attribution.')
    return ctx.require('spacexsi', r'Grok 5 scored the highest of the frontier models we tested, saturating the GNC test suite', r'Grok 5 sets a new record on TeslaBench', note=q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
