import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-competing-plans', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra usage limits', 'quote': 'roughly matching Google AI Ultra on Gemini 4 Neon and Claude Ultra on Opus 5.5'}


def check(ctx):
    return ctx.require('semianalysis_', r'level with Google AI Ultra on Gemini 4 Neon \(\$10,436\), and close to Claude Ultra on Opus 5\.5 \(\$11,726\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
