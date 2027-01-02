import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-model-taxonomy', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': 'Willison maps a rapid leap from agent-class models to goal-class systems and recent imagination-class releases like Claude Opus five point six, GPT six point three Astra, and Gemini four Neon'}


def check(ctx):
    return ctx.require('simonw', r'released in November 2025.*first agent-class models', r'next big upgrade came in June 2026', r'I call these goal-class models', r'Claude Opus 5\.6 from Anthropic', r'GPT-6\.3 Astra from OpenAI', r'Gemini 4 Neon from Google', r'I.ve started to think of these as imagination-class models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
