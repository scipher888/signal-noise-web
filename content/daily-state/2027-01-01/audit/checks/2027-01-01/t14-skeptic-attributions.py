import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-skeptic-attributions', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Grok 5 beta', 'quote': 'skeptics cite gated access, a 45-day lag behind Neon, and questions over rival refusals on FrontierRSI'}


def check(ctx):
    q = ctx.find('natolambert', r'45 days behind neon on AA and I bet much further behind in real world usage')
    if not q:
        return ctx.need('natolambert', None, 'Verify the attribution and benchmark scope of the 45 days.')
    return ctx.require('spacexsi2', r'Gated availability & hype:.*request-gated beta', r'Grok 5 takes #1 on FrontierRSI', r'Would it still win if we dropped the four tasks Claude refused\?', note=q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
