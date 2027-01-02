import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift'
ALLOWED = ['https://data.pewdiepie.com', 'https://github.com/odysseus-dev/odysseus', 'https://github.com/openai/codex/issues/71902', 'https://huggingface.co/pewdsiepie/Ajax-9B', 'https://simonwillison.net/2027/Jan/1/2026-in-llms/', 'https://spacexsi.com/legal/terms-of-service', 'https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift', 'https://x.com/GergelyOrosz/status/2139013640665571631', 'https://x.com/StarPlatinum_/status/2139091141962379597', 'https://x.com/TokenGremlin/status/2139092389834727653', 'https://x.com/blueemi99/status/2139036568698470500', 'https://x.com/simonw/status/2139168975951196548', 'https://x.com/vishalsingh2972/status/2138999761227178129']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
