import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://www.anthropic.com/research/social-science-rct'
ALLOWED = ['https://cohere.com/blog/transcribe-2', 'https://github.com/honojs/hono/releases/tag/v5.0.0', 'https://simonwillison.net/2026/Dec/7/transcribe-2/', 'https://www.anthropic.com/research/social-science-rct', 'https://x.com/emollick/status/2130136492358201712', 'https://x.com/honojs/status/2130138379635560496', 'https://x.com/honojs/status/2130138643042099626', 'https://x.com/honojs/status/2130138911154585855', 'https://x.com/simonw/status/2130056958887780487']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
