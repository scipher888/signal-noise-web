import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi'
ALLOWED = ['https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/', 'https://github.com/DavidBellamy/claude-sift-beacon-evidence', 'https://ramp.com/data/open-source-models-for-enterprise-cybersecurity', 'https://www.hallattorneys.com/dockets/anthropic', 'https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi', 'https://x.com/DarioAmodei/status/2138418069097906601', 'https://x.com/Houseofyogi/status/2138308094727799210', 'https://x.com/Layton_Gott/status/2138324506456273399', 'https://x.com/PolymarketMoney/status/2138277174163726759', 'https://x.com/Ric_RTP/status/2138327815506334154', 'https://x.com/StarPlatinum_/status/2138302234307752107', 'https://x.com/TheProfInvestor/status/2138308904522240316', 'https://x.com/gadi_neelesh/status/2138594130121101567', 'https://x.com/kimmonismus/status/2138305950477881835', 'https://x.com/liolio67671/status/2138311512636977350', 'https://x.com/natolambert/status/2138387031772328426', 'https://x.com/superalesha/status/2138432482727116916', 'https://x.com/synthwavedd/status/2138305556473319664']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
