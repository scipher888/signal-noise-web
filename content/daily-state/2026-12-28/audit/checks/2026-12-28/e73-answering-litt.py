import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-answering-litt', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'Graczyk was answering University of Toronto math professor Daniel Litt'}


def check(ctx):
    return ctx.require('anthropic2', r'University of Toronto math professor Daniel Litt with a question', r'Michael Graczyk replied on X', r'By Sunday, the reply to Litt was all over X')


if __name__ == '__main__':
    run_cli(CLAIM, check)
