import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-jimmykane-june', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'jimmykane traced the feature back to June second releases'}


def check(ctx):
    return ctx.require('chatgpt2', r'jimmykane commented on Jan 1, 2027', r'I inspected seven historical Codex Desktop releases and independently corroborated the June timeline', r'The earliest verified release containing the dedicated raw-diff analytics implementation was 26\.601\.20914 \(June 2, 2026\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
