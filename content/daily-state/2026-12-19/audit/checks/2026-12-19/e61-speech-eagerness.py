import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-speech-eagerness', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Live-1.2', 'quote': 'a speech eagerness parameter'}


def check(ctx):
    return ctx.require('openai', r'new speech_eagerness parameter')


if __name__ == '__main__':
    run_cli(CLAIM, check)
