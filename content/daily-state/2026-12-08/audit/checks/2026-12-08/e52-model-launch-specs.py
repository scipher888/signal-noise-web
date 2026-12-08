import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-model-launch-specs', 'artifact': 'episode', 'type': 'attribution', 'story': 'Cohere Transcribe', 'quote': 'Cohere shipped Transcribe 2, a two billion parameter model, alongside a four hundred fifty million parameter Nano variant under an Apache two point zero license'}


def check(ctx):
    return ctx.require('cohere', r'Today, we.re releasing Cohere Transcribe 2 and Transcribe 2 Nano', r'\b2B\s*\(Transcribe 2\)', r'\b450M\s*\(Transcribe 2 Nano\)', r'Both models are released under Apache 2\.0')


if __name__ == '__main__':
    run_cli(CLAIM, check)
