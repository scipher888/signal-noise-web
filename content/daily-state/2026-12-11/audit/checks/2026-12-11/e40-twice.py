import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-twice', 'artifact': 'episode', 'type': 'number', 'story': 'Model Seven evaluation', 'quote': 'reported nothing hit twice'}


def check(ctx):
    return ctx.require('tokengremlin', r'Another said "nothing hit" twice while a failure was still open', note='Unverified third-party summary; Asad also reports the repetition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
