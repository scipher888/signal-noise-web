import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://www.anthropic.com/news/expanding-safeguards-ai-research'
ALLOWED = ['https://arstechnica.com/ai/2026/12/google-drops-ai-version-numbers-announces-gemini-helium-as-new-lightweight-option/', 'https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/', 'https://dev.meta.ai/models/muse-glimmer', 'https://openai.com/index/introducing-gpt-live-1-2/', 'https://www.anthropic.com/news/expanding-safeguards-ai-research', 'https://x.com/ArtificialAnlys/status/2133972228161327373', 'https://x.com/ArtificialAnlys/status/2134039172801605859', 'https://x.com/GoogleDeepMind/status/2133963958016999919', 'https://x.com/MiaAI_lab/status/2134046850306957713', 'https://x.com/MichaelGannotti/status/2134247692268179739', 'https://x.com/Miles_Brundage/status/2134162846309322810', 'https://x.com/OpenAI/status/2133960979360985268', 'https://x.com/SemiAnalysis_/status/2134000809830412641', 'https://x.com/Teknium/status/2134139644140834853', 'https://x.com/arena/status/2133970152219971841', 'https://x.com/demishassabis/status/2133966950648643796', 'https://x.com/emollick/status/2133973655617150994', 'https://x.com/gdb/status/2133993424911282209', 'https://x.com/jumperz/status/2134149290658271495', 'https://x.com/natolambert/status/2134261340361445421', 'https://x.com/ramez/status/2134126441935900958']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
