import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-model-progression', 'artifact': 'episode', 'type': 'comparison', 'story': 'Willison review', 'quote': 'a rapid leap from agent-class models to goal-class systems and recent imagination-class releases'}


def check(ctx):
    return ctx.require('simonw', r'released in November 2025.*first agent-class models', r'next big upgrade came in June 2026', r'I call these goal-class models', r'most recent model releases from November and December justify introducing a third category', r'I.ve started to think of these as imagination-class models', note='The dates support the within-year progression in Willison’s taxonomy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
