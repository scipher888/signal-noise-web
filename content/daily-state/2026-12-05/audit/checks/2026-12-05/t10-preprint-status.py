import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-preprint-status', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Atlantic-CC dataset', 'quote': 'In a preprint'}


def check(ctx):
    return ctx.require('framing', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade')


if __name__ == '__main__':
    run_cli(CLAIM, check)
