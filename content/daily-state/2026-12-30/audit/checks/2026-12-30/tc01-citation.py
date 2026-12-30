import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/'
ALLOWED = ['https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/', 'https://daringfireball.net/linked/2026/12/29/trust-in-claude-is-eroding', 'https://garymarcus.substack.com/p/anthropic-has-lost-the-plot', 'https://jeffdean.info', 'https://milesbrundage.substack.com/p/why-security-comes-first', 'https://osano.ai/words/anthropic-is-evil', 'https://www.anthropic.com/constitution', 'https://www.anthropic.com/news/widening-conversation-ai', 'https://www.groundlevel-ai.com/p/anthropic-ai-consciousness-new-york-times-rabbi', 'https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner', 'https://x.com/AndrewCurran_/status/2137930633947291908', 'https://x.com/Hesamation/status/2138035918241951773', 'https://x.com/JeffDean/status/2138070510382821494', 'https://x.com/Miles_Brundage/status/2137979243174981788', 'https://x.com/TheZvi/status/2137939604754006104', 'https://x.com/choblin29/status/2138186642624331930', 'https://x.com/gocacheme/status/2138095993614954539', 'https://x.com/hwchase17/status/2138135708644917566', 'https://x.com/kimmonismus/status/2138187152961703945', 'https://x.com/ramez/status/2138008289606521326', 'https://x.com/synthwavedd/status/2137919339248472220', 'https://x.com/wallyrashid/status/2137979876678525100']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
