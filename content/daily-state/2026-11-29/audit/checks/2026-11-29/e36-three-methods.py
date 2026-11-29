import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-three-methods', 'artifact': 'episode', 'type': 'number', 'story': 'AISI monitor study', 'quote': 'they found three ways through'}


def check(ctx):
    return ctx.require('uk2', r'one of four attack generation methods', r'Basic prompting: where', r'Optimised prompting: where', r'Agent training: where', r'Transcript editing: where', r'minimally optimised versions of the stronger methods', note='Three stronger methods in addition to the basic baseline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
