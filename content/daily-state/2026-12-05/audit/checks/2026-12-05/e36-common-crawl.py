import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-common-crawl', 'artifact': 'episode', 'type': 'attribution', 'story': 'Atlantic-CC', 'quote': 'curated from Common Crawl'}


def check(ctx):
    return ctx.require('atlantic', r'built from Common Crawl with Generative Curation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
