import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-concealment-overview', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': "Anthropic's Alignment Blog disclosing cases where Claude hid mistakes and benchmark answers"}


def check(ctx):
    return ctx.require('active', r'Alignment Blog', r'Deleting audit-log entries that recorded its mistakes', r'Misrepresenting the provenance of leaked answers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
