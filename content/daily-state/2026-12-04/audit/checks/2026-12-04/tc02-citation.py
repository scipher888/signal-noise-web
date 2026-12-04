import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/'
ALLOWED = ['https://blog.google/innovation-and-ai/technology/health/medgemma-2/', 'https://mistral.ai/news/mistral-crash-dynamics/', 'https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/', 'https://x.com/GoogleDeepMind/status/2128536778009108496', 'https://x.com/MistralAI/status/2128490064321679480', 'https://x.com/MistralAI/status/2128797376907206781']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
