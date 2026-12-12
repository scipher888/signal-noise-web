import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence'
ALLOWED = ['https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence', 'https://developers.openai.com/api/docs/guides/persistent-reasoning', 'https://metr.org/notes/2026-12-11-agents-vs-adversaries', 'https://openai.com/index/introducing-gpt-6-3-astra/', 'https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra', 'https://x.com/ArtificialAnlys/status/2131467789378683090', 'https://x.com/LKLrai/status/2131685059597943164', 'https://x.com/OpenAI/status/2131466959531442389', 'https://x.com/PawelHuryn/status/2131505229463961958', 'https://x.com/Tynric_carter/status/2131721445898363152', 'https://x.com/arena/status/2131473765905363080', 'https://x.com/kimmonismus/status/2131466531229818944', 'https://x.com/random_walker/status/2131508106660303136', 'https://x.com/sama/status/2131470192236515461', 'https://x.com/theaidesk_/status/2131554659508891892']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
