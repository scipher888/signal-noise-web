import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-full-parameter-count', 'artifact': 'episode', 'type': 'number', 'story': 'Cohere Transcribe', 'quote': 'a two billion parameter model'}


def check(ctx):
    return ctx.require('cohere', r'\b2B\s*\(Transcribe 2\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
