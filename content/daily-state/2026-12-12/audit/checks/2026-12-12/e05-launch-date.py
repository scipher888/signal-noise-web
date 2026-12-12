import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-launch-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra launch', 'quote': "Yesterday brought OpenAI's launch of GPT-6.3 Astra"}


def check(ctx):
    q = ctx.find('theverge', r'OpenAI is rolling out GPT-6\.3 Astra')
    if q and ctx.find('theverge', r'Dec 11, 2026, 7:00 PM UTC') and ctx.art_has(r'December 12(?:th)?, 2026'):
        return ctx.ok('theverge', q, 'Dated December 11, one day before the stated edition date.')
    return ctx.need('theverge', q, 'Verify the launch date against the edition date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
