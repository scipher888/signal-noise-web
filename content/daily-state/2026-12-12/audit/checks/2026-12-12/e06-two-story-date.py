import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-two-story-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR case studies', 'quote': "Yesterday brought OpenAI's launch of GPT-6.3 Astra and new adversarial case studies from the evaluation nonprofit METR"}


def check(ctx):
    q = ctx.find('metr', r'we present observations from three preliminary case studies of agents in adversarial scenarios')
    if q and ctx.find('metr', r'December 11, 2026') and ctx.find('metr', r'is a nonprofit that studies the most advanced AI agents') and ctx.find('theverge', r'Dec 11, 2026, 7:00 PM UTC') and ctx.find('theverge', r'OpenAI is rolling out GPT-6\.3 Astra') and ctx.art_has(r'December 12(?:th)?, 2026'):
        return ctx.ok('metr', q, 'The METR note and The Verge rollout report are both dated December 11.')
    return ctx.need('metr', q, 'Verify both publication dates and attributions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
