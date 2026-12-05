import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-dataset-builder-and-cascade', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Atlantic-CC dataset', 'quote': 'Stanford-led researchers built the 17.1-trillion-token Atlantic-CC dataset using a distilled curation cascade'}


def check(ctx):
    q = ctx.find('framing', r'Stanford-led researchers release Atlantic-CC, a 17\.1T-token model-curated Common Crawl dataset')
    p = ctx.find('atlantic', r'distilled the LLM into a fast cascade of three classifiers')
    if q and p:
        return ctx.ok('atlantic', p, q)
    return ctx.need('atlantic', p, 'Require both Stanford-led attribution with corpus size and the documented distillation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
