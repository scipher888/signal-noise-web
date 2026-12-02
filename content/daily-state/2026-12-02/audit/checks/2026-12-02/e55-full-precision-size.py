import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-full-precision-size', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'full precision tops two point two terabytes'}


def check(ctx):
    return ctx.require('amazon', r'\bfull.precision\b.*(?:over|more than|exceeds|tops)\s+2\.2\s*(?:TB|terabytes)\b', note='The weight dtype and storage basis are not established by parameter count alone.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
