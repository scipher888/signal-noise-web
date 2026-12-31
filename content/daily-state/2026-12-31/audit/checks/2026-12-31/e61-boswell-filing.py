import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-boswell-filing', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': 'A proposed fifty-six-page federal class action lawsuit, Boswell versus Anthropic, was filed in Northern California on December thirtieth over Claude Desktop tracking'}


def check(ctx):
    return ctx.require('anthropic', r'Anthropic Claude Desktop Privacy Class Action Complaint', r'N\.D\. Cal\. · No\. 3:26-cv-17205 · ECF No\. 1 · Filed December 30, 2026', r'Boswell v\. Anthropic, PBC · 56 pages', r'no class has been certified')


if __name__ == '__main__':
    run_cli(CLAIM, check)
