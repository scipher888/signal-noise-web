import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-metr-reduced-filters', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR case studies', 'quote': 'using models with reduced refusal filters'}


def check(ctx):
    q = ctx.find('metr', r'The eight runs we collected are based on models with advanced cyber capabilities and reduced classifiers that, further, did not refuse this task')
    if not q:
        return ctx.need('metr', None, 'Verify the filter configuration.')
    if ctx.art_has(r'(?:cyber runs|King of the Infra)[^.!?]{0,100}reduced (?:refusal filters|classifiers)|reduced (?:refusal filters|classifiers)[^.!?]{0,100}(?:cyber runs|King of the Infra)'):
        return ctx.ok('metr', q)
    return ctx.fail('metr', q, 'Specify that reduced classifiers were documented for King of the Infra, not for every case study.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
