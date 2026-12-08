import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-apache-license', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Cohere Transcribe', 'quote': 'under an Apache two point zero license'}


def check(ctx):
    return ctx.require('cohere', r'Both models are released under Apache 2\.0')


if __name__ == '__main__':
    run_cli(CLAIM, check)
