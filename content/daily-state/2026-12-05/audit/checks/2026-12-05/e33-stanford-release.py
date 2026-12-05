import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-stanford-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Atlantic-CC', 'quote': 'a Stanford-led team released a preprint and open codebase'}


def check(ctx):
    return ctx.require('framing', r'Stanford-led researchers release Atlantic-CC', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade', r'Author-published open-source reproduction repository')


if __name__ == '__main__':
    run_cli(CLAIM, check)
