import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia'
ALLOWED = ['https://alignment.anthropic.com/reports/active-concealment-of-information', 'https://anthropic.com/institute/scaling-agents', 'https://openai.com/index/dynamic-weird-machine-programming', 'https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia', 'https://x.com/AnthropicAI/status/2132907661876142081', 'https://x.com/AnthropicAI/status/2132933588140392879', 'https://x.com/AnthropicAI/status/2132995845255803075', 'https://x.com/BRICSinfo/status/2132892590965932477', 'https://x.com/OpenAI/status/2132963443158511930', 'https://x.com/Polymarket/status/2133006443846504496', 'https://x.com/dummerspast39/status/2132853768748159321', 'https://x.com/emollick/status/2132866483365835141', 'https://x.com/gdb/status/2132974166089359449', 'https://x.com/kimmonismus/status/2132849928644784286', 'https://x.com/rohit3a/status/2132948563080425633']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
