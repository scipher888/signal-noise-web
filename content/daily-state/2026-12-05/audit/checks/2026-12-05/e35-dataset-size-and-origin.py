import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-dataset-size-and-origin', 'artifact': 'episode', 'type': 'number', 'story': 'Atlantic-CC', 'quote': 'Their Atlantic-CC dataset packs seventeen point one trillion tokens curated from Common Crawl'}


def check(ctx):
    return ctx.require('atlantic', r'Atlantic-CC is a 17\.1T-token open pretraining dataset built from Common Crawl with Generative Curation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
