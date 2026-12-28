import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-constitution-scope', 'artifact': 'episode', 'type': 'comparison', 'story': 'Graczyk oversight clash', 'quote': 'bars killing a large fraction of humanity rather than any human'}


def check(ctx):
    q = ctx.find('anthropic2', r'Anthropic says its seven absolute prohibitions aren.t exhaustive')
    if q:
        return ctx.fail('anthropic2', q, 'The quoted clause specifies a large fraction; that does not establish that the constitution leaves other killings unbarred.')
    return ctx.need('anthropic2', None, 'Verify the distinction between this clause and the full rules.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
