import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-allowed-work', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic pretraining restrictions', 'quote': 'general coding and non-language-model machine learning remain allowed'}


def check(ctx):
    return ctx.require('anthropic', r'Coding and machine-learning work on models other than LLMs.*aren.t targeted', note='These uses are not targeted; the source separately warns of false positives.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
