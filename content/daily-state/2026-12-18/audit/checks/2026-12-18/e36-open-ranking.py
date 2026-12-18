import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-open-ranking', 'artifact': 'episode', 'type': 'comparison', 'story': 'NemoChonks', 'quote': 'ranking third overall among open-weight models and highest outside China'}


def check(ctx):
    return ctx.require('artificialanlys', r'Mistral 5 Flash \(max\) and Mistral 5 Nano \(max\) rank third and fifth respectively among open weights models in the Intelligence Index', r'Mistral 5 Flash \(max\) scores 40.*highest of any open weights model developed outside of China')


if __name__ == '__main__':
    run_cli(CLAIM, check)
