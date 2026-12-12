import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-usage-limits', 'artifact': 'episode', 'type': 'number', 'story': 'Astra launch', 'quote': 'tripling usage limits for paid subscribers'}


def check(ctx):
    q = ctx.find('gpt', r'increasing GPT-6\.3 Astra usage by 3x compared to GPT-6\.2 Astra for ChatGPT Plus, Pro, and Business users')
    if q and ctx.art_has(r'Plus,? Pro,? and Business'):
        return ctx.ok('gpt', q)
    if q:
        return ctx.fail('gpt', q, 'The 3x increase is specified for Plus, Pro, and Business, not paid subscribers as a whole.')
    return ctx.need('gpt', None, 'Verify the increase and eligible plans.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
