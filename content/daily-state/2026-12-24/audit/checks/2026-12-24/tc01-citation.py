import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://blog.redwoodresearch.org/p/my-personal-takes-on-metrs-alignment'
ALLOWED = ['https://arstechnica.com/ai/2026/12/ars-live-from-an-ai-bill-of-rights-to-state-level-action/', 'https://blog.redwoodresearch.org/p/my-personal-takes-on-metrs-alignment', 'https://openai.com/index/animating-worlds/', 'https://openai.com/index/surprising-agent-behavior-in-eim1/', 'https://www.theverge.com/ai-artificial-intelligence/1062107/anthropic-metr-evaluation-cheating-safeguards', 'https://x.com/KalshiAI/status/2135774499307995585', 'https://x.com/Miles_Brundage/status/2135768261686124609', 'https://x.com/Miles_Brundage/status/2136024668947755095', 'https://x.com/Mr_Salio/status/2135792690763616703', 'https://x.com/OpenAI/status/2135793003688288338', 'https://x.com/TheZvi/status/2135768499305722108', 'https://x.com/TheZvi/status/2135885808796061849', 'https://x.com/deanwball/status/2135925858934169703', 'https://x.com/deanwball/status/2135929616883683492', 'https://x.com/emollick/status/2135947844054114547', 'https://x.com/kimmonismus/status/2135836405548880103', 'https://x.com/natolambert/status/2135815643551170726', 'https://x.com/sama/status/2135841878721589325', 'https://x.com/sebkrier/status/2135985274463101084']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
