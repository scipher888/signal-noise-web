import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/'
ALLOWED = ['https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/', 'https://github.com/openai/math', 'https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants', 'https://news.ycombinator.com/item?id=50867875', 'https://news.ycombinator.com/item?id=50869920', 'https://x.com/App0zai/status/2131841391533957497', 'https://x.com/BenjaminNorton/status/2131913947045573096', 'https://x.com/Harshit_io777/status/2131810967055151110', 'https://x.com/LuminaBench/status/2131805168446349472', 'https://x.com/gladstein/status/2131871279842255286', 'https://x.com/natolambert/status/2131822602456834290']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
