import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-open-source-skill', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Post-quantum audit tool', 'quote': 'open-source post-quantum audit skill'}


def check(ctx):
    return ctx.require('framing', r'Author-reported open-source repository \(MIT license\)', note='The repository is the post-quantum audit skill repository described in this story.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
