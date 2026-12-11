import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://openai.com/index/reconstructing-molecular-structures-with-ai'
ALLOWED = ['https://anthropic.com/news/risk-report-updates', 'https://institute.anthropic.com/your-thoughts-on-ai', 'https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment', 'https://openai.com/index/reconstructing-molecular-structures-with-ai', 'https://x.com/AnthropicAI/status/2131077830750732795', 'https://x.com/AnthropicAI/status/2131186019987063040', 'https://x.com/OpenAI/status/2131129311134650805', 'https://x.com/Polymarket/status/2131128302836298194', 'https://x.com/TokenGremlin/status/2131197496944910417', 'https://x.com/asad0801/status/2131340155286151264', 'https://x.com/deanwball/status/2131127768863912302', 'https://x.com/ramez/status/2131249734576947211']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
