import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-aestherml-speculation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia rumor', 'quote': 'AestherML speculated consumer cards with one hundred twenty-eight gigabytes of memory would collapse closed labs'}


def check(ctx):
    q = ctx.find('aestherml', r'consumer GPUs with as little as 128GB of memory the closed ecosystem completely collapses')
    return ctx.fail('aestherml', q, 'The post predicts collapse of the closed ecosystem, not explicitly collapse of individual closed labs.') if q else ctx.need('aestherml', None, 'Need the post’s wording and the object of its prediction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
