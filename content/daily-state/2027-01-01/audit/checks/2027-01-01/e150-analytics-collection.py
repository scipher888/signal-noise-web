import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e150-analytics-collection', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'analytics code to sweep up unignored environment files or independent edits from another terminal'}


def check(ctx):
    return ctx.require('chatgpt', r'Any unignored local file is uploaded in plaintext:.*\.env\.local in our test repo is one example', r'independent edits in VS Code, Vim, or a terminal.*bundled automatically on later turns')


if __name__ == '__main__':
    run_cli(CLAIM, check)
