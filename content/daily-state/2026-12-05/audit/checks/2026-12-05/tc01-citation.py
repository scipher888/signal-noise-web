import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://www.anthropic.com/research/measuring-capabilities-pacing-frontier'
ALLOWED = ['https://arxiv.org/abs/2612.02061', 'https://arxiv.org/abs/2612.06003', 'https://bfl.ai/research/flung', 'https://github.com/marin-community/atlantic-cc', 'https://www.anthropic.com/research/measuring-capabilities-pacing-frontier', 'https://x.com/AnthropicAI/status/2128932614069444731', 'https://x.com/Sam_McCandlish/status/2128885908955160845', 'https://x.com/adnenabdessaied/status/2128888838395461903', 'https://x.com/jeremyphoward/status/2129159783680983258', 'https://x.com/jeremyphoward/status/2129164741318955441', 'https://x.com/krishnanrohit/status/2128901221234933787', 'https://x.com/krishnanrohit/status/2128914966833135634', 'https://x.com/michaelryan207/status/2128902066462740623', 'https://x.com/ramez/status/2128969599442096316', 'https://x.com/ramez/status/2129043883241968069', 'https://x.com/ramez/status/2129083753737916721']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
