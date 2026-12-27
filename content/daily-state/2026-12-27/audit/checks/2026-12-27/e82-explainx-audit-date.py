import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-explainx-audit-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok claims', 'quote': 'A December twenty-seventh explainx.ai audit stresses nothing is verified'}


def check(ctx):
    return ctx.require('spacex', r'explainx\.ai Blog', r'By Yash Thakker.*Dec 27, 2026', r'Today the second list for Grok 4\.8 is empty', note='Refers to independent verification of the vendor’s Grok claims, not to all statements in the article.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
