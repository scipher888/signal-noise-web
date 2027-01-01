import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass'
ALLOWED = ['https://github.com/DavidBellamy/claude-sift-beacon-evidence', 'https://github.com/openai/codex/issues/71902', 'https://latent.space/p/ainews-grok-5/', 'https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass', 'https://river.ai/river-1-base', 'https://spacexsi.com/news/grok-5', 'https://x.com/AnthropicAI/status/2138823724597948788', 'https://x.com/ArtificialAnlys/status/2138740972381184323', 'https://x.com/DrTomsLens/status/2138724762478313979', 'https://x.com/HarshithLucky3/status/2138678364751970339', 'https://x.com/LuminaBench/status/2138665871597854956', 'https://x.com/Pirat_Nation/status/2138801190578053320', 'https://x.com/SawyerMerritt/status/2138739974723813555', 'https://x.com/SemiAnalysis_/status/2138743159324660041', 'https://x.com/natolambert/status/2138749925655515338', 'https://x.com/perrymetzger/status/2138717506634465674', 'https://x.com/ramez/status/2138854053140644310', 'https://x.com/tony_davis_x/status/2138671954911527152']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
