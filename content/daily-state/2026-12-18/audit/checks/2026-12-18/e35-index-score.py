import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-index-score', 'artifact': 'episode', 'type': 'number', 'story': 'NemoChonks', 'quote': 'On Artificial Analysis, Flash scored forty on the Intelligence Index'}


def check(ctx):
    return ctx.require('artificialanlys', r'Mistral 5 Flash \(max\) scores 40 on the Artificial Analysis Intelligence Index')


if __name__ == '__main__':
    run_cli(CLAIM, check)
