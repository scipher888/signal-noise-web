import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-opus-interval', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent security', 'quote': 'less than a year earlier'}


def check(ctx):
    return ctx.require('framing', r'Opus 4(?!\d|\.\d).*less than a year earlier', note='The relative timing of the two results is not in the scan.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
