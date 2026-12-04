import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-builder-regulation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'leaving regulatory work to the app builder'}


def check(ctx):
    q = ctx.find('googledeepmind', r'the regulatory work lands on the builder, not on Google')
    return ctx.need('googledeepmind', q, 'The reply states this allocation; verify the applicable legal responsibilities separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
