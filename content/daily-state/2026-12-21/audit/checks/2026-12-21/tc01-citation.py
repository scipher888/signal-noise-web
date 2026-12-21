import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/'
ALLOWED = ['https://a16z.news/p/charts-of-the-break-peering-into', 'https://arxiv.org/abs/2612.25872', 'https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/', 'https://verne.sh/goodbye-anthropic/', 'https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html', 'https://www.theverge.com/ai-artificial-intelligence/1060034/openai-eim1-ai-safety-incident-goal-drift', 'https://x.com/AddySein2441/status/2134654595989397985', 'https://x.com/Miles_Brundage/status/2134829501188395190', 'https://x.com/a16z/status/2134687275862925564', 'https://x.com/joshmanders/status/2134693562226720839', 'https://x.com/krishnanrohit/status/2134831659774333124', 'https://x.com/natolambert/status/2134792552167669919', 'https://x.com/o_lacombe/status/2134754804689768770', 'https://x.com/ramez/status/2134863943407661076', 'https://x.com/sebkrier/status/2134826709665079741', 'https://x.com/unusual_whales/status/2134834993616609672']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
