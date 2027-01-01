import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-greeting-files', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'Typing a single greeting swept up uncommitted code edits and unignored untracked files including environment files with synthetic keys'}


def check(ctx):
    return ctx.require('chatgpt', r'Sending a single greeting in ChatGPT Desktop triggers.*plaintext workspace diffs', r'Uncommitted proprietary_algo\.py; untracked.*\.env\.local \(synthetic AWS, Stripe, Postgres strings\)', r'untracked files outside \.gitignore')


if __name__ == '__main__':
    run_cli(CLAIM, check)
