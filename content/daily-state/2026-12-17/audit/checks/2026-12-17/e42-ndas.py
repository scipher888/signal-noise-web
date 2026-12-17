import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-ndas', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'void whistleblower nondisclosure agreements'}


def check(ctx):
    return ctx.require('dummerspast39', r'Void every NDA that silences AI whistleblowers', note='The quoted summary concerns NDAs that silence whistleblowers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
