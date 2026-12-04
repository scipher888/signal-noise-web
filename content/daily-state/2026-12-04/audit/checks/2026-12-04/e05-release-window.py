import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-release-window', 'artifact': 'episode', 'type': 'number', 'story': 'Opening', 'quote': 'Over the past twenty-four hours, Mistral previewed Crashtral and Google DeepMind released MedGemma 2'}


def check(ctx):
    return ctx.need('medgemma', ctx.find('medgemma', r'December 3, 2026'), 'A calendar date without both announcement times and the episode cutoff does not establish a 24-hour window.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
