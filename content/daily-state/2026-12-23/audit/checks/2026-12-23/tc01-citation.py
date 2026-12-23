import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/'
ALLOWED = ['https://blog.google/innovation-and-ai/models-and-research/google-deepmind/security-oversight-ai-agents/', 'https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/', 'https://mistral.ai/news/mistral-discovery/', 'https://www.anthropic.com/research/will-claude-discover-dark-matter', 'https://x.com/0x0SojalSec/status/2135417697869734288', 'https://x.com/AnthropicAI/status/2135433803820892562', 'https://x.com/GoogleDeepMind/status/2135379373309960493', 'https://x.com/Miles_Brundage/status/2135547165741347036', 'https://x.com/MistralAI/status/2135411818650534072', 'https://x.com/TheZvi/status/2135521827598344469', 'https://x.com/TheZvi/status/2135522374812303695', 'https://x.com/antinuous_/status/2135465421289726115', 'https://x.com/emollick/status/2135579522304991563', 'https://x.com/krishnanrohit/status/2135565681236283659', 'https://x.com/r0ck3t23/status/2135568270279258201', 'https://x.com/ramez/status/2135517369418314223']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
