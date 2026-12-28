import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-seven-others', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'seven other labs and internet companies'}


def check(ctx):
    return ctx.require('gemini', r'We joined seven other AI labs and internet companies')


if __name__ == '__main__':
    run_cli(CLAIM, check)
