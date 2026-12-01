import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-authoring-convenience', 'artifact': 'episode', 'type': 'attribution', 'story': 'Truss', 'quote': 'Traditional languages optimize for human typing convenience'}


def check(ctx):
    return ctx.require('btaylor2', r'Traditional programming languages were designed for the ergonomics of human authors, effectively optimizing for the convenience of writing code')


if __name__ == '__main__':
    run_cli(CLAIM, check)
