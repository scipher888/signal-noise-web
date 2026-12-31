import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-complaint-pages', 'artifact': 'episode', 'type': 'number', 'story': 'Claude telemetry', 'quote': 'fifty-six-page federal class action lawsuit'}


def check(ctx):
    return ctx.require('anthropic', r'Boswell v\. Anthropic, PBC · 56 pages', r'Claude Desktop Privacy Class Action Complaint', r'3:26-cv-17205')


if __name__ == '__main__':
    run_cli(CLAIM, check)
