import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-september-beacon', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': 'A September beacon sample allegedly sent plaintext private chat titles'}


def check(ctx):
    return ctx.require('anthropic2', r'beacon response \(2026-09-11', r'beacon received plaintext private conversation titles')


if __name__ == '__main__':
    run_cli(CLAIM, check)
