import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-filing', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'attorneys general from Rhode Island, Kentucky, New Hampshire, and New Mexico filed a one-hundred-ten-page federal lawsuit in Rhode Island yesterday against OpenAI, Anthropic, Google, Meta, SpaceX, and Chinese labs DeepSeek, Alibaba, Moonshot, and Zhipu'}


def check(ctx):
    q = ctx.find('four2', r'filed in federal district court in Rhode Island, targets OpenAI, Meta, Anthropic, Google and SpaceX.*DeepSeek, Alibaba, Moonshot and Zhipu')
    a = ctx.find('four2', r'attorneys general of Rhode Island, Kentucky, New Hampshire and New Mexico')
    d = ctx.find('framing', r'complaint filed December 16, 2026 in Rhode Island')
    p = ctx.find('dummerspast39', r'US states just filed a 110-page federal lawsuit')
    return ctx.need('four2', q, 'Defendants, court, states and date are corroborated; verify page count against the filing, not solely ' + p) if q and a and d and p else ctx.need('four2', q, 'Verify filing details and page count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
