import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-gene-token-count', 'artifact': 'episode', 'type': 'number', 'story': 'CellGemma', 'quote': 'nearly twenty thousand dedicated human gene tokens'}


def check(ctx):
    q = ctx.find('googledeepmind', r"CellGemma's 20,256 gene-symbol tokens")
    return ctx.need('googledeepmind', q, 'The model card rounds to 20K; the only exact count in the snapshot is an unverified reply and is above 20,000.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
