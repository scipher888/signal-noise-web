import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-live-word-updates', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Willison transcription app', 'quote': 'updating words live as speech arrives'}


def check(ctx):
    return ctx.require('cohere2', r'live transcription mode, which displays results directly as you talk', r'The UI occasionally has to replace a word.*when the extended audio clip reveals')


if __name__ == '__main__':
    run_cli(CLAIM, check)
