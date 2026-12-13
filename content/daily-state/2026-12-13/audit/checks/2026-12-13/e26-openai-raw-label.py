import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-openai-raw-label', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'OpenAI labels the collection raw research data rather than polished papers'}


def check(ctx):
    return ctx.require('openai2', r'In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
