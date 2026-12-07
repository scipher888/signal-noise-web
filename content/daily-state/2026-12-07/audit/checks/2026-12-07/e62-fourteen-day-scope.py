import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-fourteen-day-scope', 'artifact': 'episode', 'type': 'number', 'story': 'Frontier AI regulation', 'quote': 'a fourteen-day capabilities waiting period on new frontier models'}


def check(ctx):
    return ctx.require('anthropic', r'For the first 14 days after training each model that advances the frontier of capabilities, we will not apply that model to research aimed at improving the capabilities of future AI models', note='Restriction on capabilities R&D, not all model use.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
