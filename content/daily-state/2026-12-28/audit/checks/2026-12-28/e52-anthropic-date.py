import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-anthropic-date', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'December eighth'}


def check(ctx):
    return ctx.require('superalesha2', r'Anthropic was first to ban this on December 8th', note='Fateev is the supplied source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
