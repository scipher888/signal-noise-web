import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/'
ALLOWED = ['https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/', 'https://github.com/waltonfuture/Riemann-8K', 'https://kotaku.com/anthropic-employee-says-that-claude-should-be-allowed-to-kill-in-some-circumstances-2001013934', 'https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/', 'https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic', 'https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes', 'https://x.com/LuminaBench/status/2137202105882460290', 'https://x.com/Miles_Brundage/status/2137320783450112250', 'https://x.com/NateSilver538/status/2137307140851474871', 'https://x.com/bobopig57/status/2137252920085344457', 'https://x.com/choblin29/status/2137203269655228897', 'https://x.com/ns123abc/status/2137275064274006346', 'https://x.com/pshs04/status/2137439680748511590', 'https://x.com/superalesha/status/2137203862679564733', 'https://x.com/superalesha/status/2137289366854848910', 'https://x.com/superalesha/status/2137440222581592116']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
