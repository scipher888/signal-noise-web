import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-cohere-launch-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'Cohere Transcribe', 'quote': "Cohere's open-weight speech recognition launch on December 7th"}


def check(ctx):
    return ctx.require('cohere', r'Dec\s+0?7,\s+2026', r'Today, we.re releasing Cohere Transcribe 2 and Transcribe 2 Nano, two open-weight models', r'open-weight speech recognition')


if __name__ == '__main__':
    run_cli(CLAIM, check)
