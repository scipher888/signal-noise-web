import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-google-spend', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': 'Google One and Gemini average twenty dollars'}


def check(ctx):
    return ctx.require('a16z2', r'Average monthly spend per paying household', r'Google One/Gemini: \$20\b', note='Combined category, not separate averages.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
