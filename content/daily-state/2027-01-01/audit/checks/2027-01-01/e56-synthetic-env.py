import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-synthetic-env', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI telemetry', 'quote': 'environment files with synthetic keys'}


def check(ctx):
    return ctx.require('chatgpt', r'\.env\.local \(synthetic AWS, Stripe, Postgres strings\)', r'outside_codex\.env \(synthetic PROD_JWT_SIGNING_KEY\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
