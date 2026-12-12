import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-toy-filter-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR case studies', 'quote': 'in preliminary toy games with reduced refusal filters'}


def check(ctx):
    q = ctx.find('metr', r'The eight runs we collected are based on models with advanced cyber capabilities and reduced classifiers that, further, did not refuse this task')
    return ctx.fail('metr', q, 'Reduced classifiers are documented for the eight cyber runs; this does not establish that all three case studies used reduced filters.') if q else ctx.need('metr', None, 'Verify which settings used reduced classifiers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
