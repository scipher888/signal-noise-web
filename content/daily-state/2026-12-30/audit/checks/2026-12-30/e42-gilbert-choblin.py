import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-gilbert-choblin', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': "Osano AI chief executive Arlo Gilbert's December twenty-eighth report and an X post by Choblin spotlighted Anthropic's zero data retention shift on Opus five point six"}


def check(ctx):
    q = ctx.find('anthropic2', r'Arlo Gilbert · December 28, 2026')
    return ctx.need('anthropic2', q, 'The byline and posts support the date and topic, but verify the exact CEO title; Gilbert says he runs Osano.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
