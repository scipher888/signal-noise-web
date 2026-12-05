import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-modernbert-size', 'artifact': 'episode', 'type': 'number', 'story': 'Atlantic-CC', 'quote': 'sixty-eight million parameter ModernBERT model'}


def check(ctx):
    return ctx.require('atlantic', r'(?:68M[- ]parameter ModernBERT|ModernBERT[^\n]{0,30}68M parameters)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
