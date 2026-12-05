import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-naam-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Loss as a safety gate', 'quote': 'Independent commentator Ramez Naam also noted a similar downward bend in pretraining loss across OpenAI, Anthropic, and frontier open-weight models alike'}


def check(ctx):
    p = r'(?=.*OpenAI)(?=.*Anthropic)(?=.*open[- ]weight)(?=.*loss)(?=.*(?:bend|accelerat))'
    q = ctx.find('ramez', p)
    if q:
        return ctx.need('ramez', q, 'Verify that Naam asserts the same trend across all three groups.')
    q = ctx.find('ramez', r'pre-training loss is _not_ a good overall capability metric')
    return ctx.fail('ramez', q, 'The cited post discusses loss as a proxy, but does not make the attributed three-way trend comparison.') if q else ctx.need('ramez', None, 'Verify attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
