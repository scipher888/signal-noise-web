import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-demo-status', 'artifact': 'episode', 'type': 'attribution', 'story': 'EmbeddingGemma', 'quote': 'Google stresses its demos are illustrative rather than approved clinical tools'}


def check(ctx):
    return ctx.require('embeddinggemma', r'Demonstrations are for illustrative purposes only and do not represent finished or approved products')


if __name__ == '__main__':
    run_cli(CLAIM, check)
