import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-pause-workaround', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison transcription app', 'quote': 'detects brief pauses and re-transcribes growing clips up to twenty seconds'}


def check(ctx):
    return ctx.require('cohere2', r'detect small pauses in the audio.*continually re-process the clip as it grows longer up to a cap of 20 seconds')


if __name__ == '__main__':
    run_cli(CLAIM, check)
