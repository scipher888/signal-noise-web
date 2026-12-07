import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://arxiv.org/html/2612.02442v1'
ALLOWED = ['https://arxiv.org/html/2612.02442v1', 'https://arxiv.org/html/2612.03914v1', 'https://www.darioamodei.com/post/we-must-pace-the-frontier-part-2', 'https://x.com/DarioAmodei/status/2129813875638100084', 'https://x.com/HowToPrompt__/status/2129838615664705902', 'https://x.com/TokenGremlin/status/2129821555152548181', 'https://x.com/ccatalini/status/2129578522733928772', 'https://x.com/ramez/status/2129756771841650977', 'https://x.com/superalesha/status/2129814834409594952']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
