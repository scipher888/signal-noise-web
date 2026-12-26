import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-defenders-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR control report', 'quote': 'Defenders note METR assumed malicious intent, left Detection and Response alerts largely untested, and saw Anthropic ship November and December patches under a no-veto publication contract'}


def check(ctx):
    q = ctx.find('metr2', r'agents may try to create RIDs for benign reasons')
    return ctx.fail('metr2', q, 'The report assumes motivation to attempt the action, not necessarily malicious intent; the defender attribution also needs evidence.') if q else ctx.need('metr2', None, 'Check assumptions, patch dates, and who made the summary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
