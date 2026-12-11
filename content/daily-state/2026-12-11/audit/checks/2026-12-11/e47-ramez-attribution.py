import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-ramez-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Model Seven evaluation', 'quote': 'On X, commentator Ramez Naam noted Anthropic still withholds the granular public data that OpenAI and Google release'}


def check(ctx):
    return ctx.require('ramez', r'We.re still waiting for detailed data from Anthropic that OpenAI and Google have released', note='Supports Naam’s attributed view, not independent confirmation of deliberate withholding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
