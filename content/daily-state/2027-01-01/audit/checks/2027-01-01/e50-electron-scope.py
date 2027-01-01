import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-electron-scope', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'the Electron shell skipped both switches for accounts outside Enterprise Zero Data Retention'}


def check(ctx):
    return ctx.require('chatgpt', r'the Electron shell skips both privacy checks', r'Official ChatGPT accounts on Desktop without Enterprise Zero Data Retention', note='Official ChatGPT account mode; not API-key or custom-endpoint mode.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
