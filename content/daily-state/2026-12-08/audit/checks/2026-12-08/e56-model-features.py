import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-model-features', 'artifact': 'episode', 'type': 'attribution', 'story': 'Cohere Transcribe', 'quote': 'Both add word-level timestamps, automatic language detection, and clean or verbatim modes across fourteen languages'}


def check(ctx):
    return ctx.require('cohere', r'Both models.*word-level timestamps, automatic language detection and configurable verbatim and clean transcription modes', r'trained on 14 languages|14 languages supported by Cohere Transcribe')


if __name__ == '__main__':
    run_cli(CLAIM, check)
