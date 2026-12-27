import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://securityonline.info/inclusionai-mitnc-license-refineicl-2/'
ALLOWED = ['https://epoch.ai/data-insights/laptop-open-models-eci-gap', 'https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026', 'https://flaviocopes.com/jensen-huang-nvidia-open-models/', 'https://mlq.ai/news/huang-says-nvidia-will-push-its-nemotron-models-to-the-language-frontier/', 'https://securityonline.info/inclusionai-mitnc-license-refineicl-2/', 'https://x.com/AI_EmeraldApple/status/2136885503974875601', 'https://x.com/BlackMambaMilli/status/2136921637933183316', 'https://x.com/Da7_Tech/status/2136839858400223581', 'https://x.com/Kalshi/status/2136923252740296708', 'https://x.com/Miles_Brundage/status/2136946958573130225', 'https://x.com/MrMikeInvesting/status/2136891810542686218', 'https://x.com/QadmiriOmar/status/2136819464457068747', 'https://x.com/XFreeze/status/2137057138157728057', 'https://x.com/XH_Lee23/status/2137054870859378931', 'https://x.com/brivael/status/2136875106525732929', 'https://x.com/coinbureau/status/2136945155831984374', 'https://x.com/jeremyphoward/status/2137053256094490738', 'https://x.com/sovereignbrah/status/2136990614604730409', 'https://x.com/teortaxesTex/status/2136966986638758126']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
