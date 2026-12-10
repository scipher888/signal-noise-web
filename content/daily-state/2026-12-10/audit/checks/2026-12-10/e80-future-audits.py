import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-future-audits', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Independent audits', 'quote': 'Until independent audits track those local footprints alongside power-plant demand'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'not independent third-party replication'), 'This is a proposed condition for future evidence; the source does not establish the scope of future audits.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
