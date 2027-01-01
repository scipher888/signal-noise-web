import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-june-second', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI telemetry', 'quote': 'June second releases'}


def check(ctx):
    return ctx.require('chatgpt2', r'The earliest verified release containing the dedicated raw-diff analytics implementation was 26\.601\.20914 \(June 2, 2026\)', note='One earliest verified release is identified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
