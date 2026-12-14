import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/'
ALLOWED = ['https://arxiv.org/abs/2612.17398', 'https://officechai.com/ai/steven-strogatz-says-openai-and-anthropics-riemann-hypothesis-work-could-point-to-a-grand-unifying-synthesis-in-math/', 'https://openai.com/index/introducing-gpt-6-3-astra/', 'https://simonwillison.net/2026/Dec/13/astra-is-a-beast', 'https://tracebit.com/blog/agents-play-games', 'https://www.anthropic.com/news/risk-report-updates', 'https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/', 'https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/', 'https://x.com/MTSlive/status/2132295130392723831', 'https://x.com/SemiAnalysis_/status/2132309660434571639', 'https://x.com/TheZvi/status/2132107167616360511', 'https://x.com/choblin29/status/2132141110076084282', 'https://x.com/choblin29/status/2132315022751658149', 'https://x.com/deanwball/status/2132164605195510032', 'https://x.com/emollick/status/2132211833134325855', 'https://x.com/emollick/status/2132220571727618099', 'https://x.com/m4lkxx/status/2132148668354441530', 'https://x.com/simonw/status/2132238660703842669', 'https://x.com/superalesha/status/2132280286738301118']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
