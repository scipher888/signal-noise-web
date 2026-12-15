import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://octopus-os.si/experiments/silent-earth/'
ALLOWED = ['https://api-docs.deepseek.com/updates', 'https://octopus-os.si/experiments/silent-earth/', 'https://openai.com/index/meet-skydive/', 'https://openai.com/index/preserving-human-understanding/', 'https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214', 'https://www.theverge.com/ai-artificial-intelligence/1055846/openai-skydive-chatgpt-computer-use', 'https://x.com/0xdierich/status/2132517041496051793', 'https://x.com/OpenAI/status/2132557293476823050', 'https://x.com/OpenAI/status/2132580140375040288', 'https://x.com/OpenAI/status/2132612939320553826', 'https://x.com/PawelHuryn/status/2132501380984086887', 'https://x.com/danshipper/status/2132552072709206345', 'https://x.com/demishassabis/status/2132667128998174833', 'https://x.com/gdb/status/2132558714838389209', 'https://x.com/kimmonismus/status/2132727916567933248']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
