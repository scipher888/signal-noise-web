import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://hamel.dev/blog/posts/benchmarks/'
ALLOWED = ['https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/', 'https://docs.mistral.ai/models/mistral-5-flash', 'https://hamel.dev/blog/posts/benchmarks/', 'https://mistral.ai/news/mistral-5/', 'https://www.alphaxiv.org/abs/2612.scaling-agentic-discovery-reveals-anomalous-biological-phenomena', 'https://www.anthropic.com/conjectures', 'https://x.com/AnthropicAI/status/2133613460378243115', 'https://x.com/ArtificialAnlys/status/2133640764735598733', 'https://x.com/DarioAmodei/status/2133656852638634030', 'https://x.com/GoogleDeepMind/status/2133608262620561906', 'https://x.com/HamelHusain/status/2133598108437316080', 'https://x.com/LuminaBench/status/2133707996576240067', 'https://x.com/MistralAI/status/2133629913743663493', 'https://x.com/SPAC89/status/2133607292570341882', 'https://x.com/SadAlbert10/status/2133601403113513273', 'https://x.com/askalphaxiv/status/2133617458837860838', 'https://x.com/kimmonismus/status/2133645669122425298', 'https://x.com/natolambert/status/2133614703955898600']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
