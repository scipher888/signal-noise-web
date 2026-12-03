import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-undisclosed-urgent-migration', 'artifact': 'episode', 'type': 'attribution', 'story': 'Public review', 'quote': 'triggering an urgent migration call without releasing technical details publicly'}


def check(ctx):
    q = ctx.find('framing', r'notes undisclosed company-reported discoveries')
    u = ctx.find('pqc', r'with the rapid evolution of SI.*expeditiously upgrade our digital infrastructure')
    if not q or not u:
        return ctx.need('pqc', u, 'Need both the nondisclosure caveat and the agencies’ stated basis for urgency.')
    return ctx.need('pqc', u, 'The release cites broader SI progress as the reason for urgency; it does not isolate this disclosure as the trigger.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
