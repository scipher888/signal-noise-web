import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-perplexity-plan', 'artifact': 'episode', 'type': 'attribution', 'story': 'River one', 'quote': 'Perplexity planning post-training'}


def check(ctx):
    return ctx.require('spacexsi2', r'Perplexity plans to post-train River-1-Base for Perplexity Computer')


if __name__ == '__main__':
    run_cli(CLAIM, check)
