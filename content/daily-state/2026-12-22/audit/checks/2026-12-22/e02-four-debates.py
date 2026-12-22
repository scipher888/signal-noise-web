import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-four-debates', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': "Today's feeds center on four debates"}


def check(ctx):
    return ctx.require('framing', r'STORY: OpenAI launches gated Voyager', r'STORY: Anthropic launches Claude Opus 5\.6', r'STORY: Anthropic pilots 14-day', r'STORY: Anthropic updates Claude.s Constitution', note='Checks the four stories selected by the scan, not the prevalence of these topics across all feeds.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
