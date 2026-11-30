import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-graph', 'artifact': 'episode', 'type': 'attribution', 'story': 'Selune', 'quote': 'Dreamscape adds a hybrid retriever and closed-world knowledge graph'}


def check(ctx):
    return ctx.require('selune', r'Hybrid RAG \+ Closed-World Knowledge Graph')


if __name__ == '__main__':
    run_cli(CLAIM, check)
