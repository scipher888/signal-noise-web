import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-books-attribution', 'artifact': 'episode', 'type': 'number', 'story': 'Claude boycott', 'quote': 'court filings alleging over seven million pirated books'}


def check(ctx):
    q = ctx.find('mitnc2', r'Anthropic downloaded over seven million pirated copies')
    if q:
        return ctx.fail('mitnc2', q, 'This is the campaign’s wording; the supplied snapshot does not establish that a filing itself alleges this total.')
    return ctx.need('mitnc2', None, 'Need the filing or an explicit attribution of the figure to it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
