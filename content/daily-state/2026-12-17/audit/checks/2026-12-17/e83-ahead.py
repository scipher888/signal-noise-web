import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-ahead', 'artifact': 'episode', 'type': 'comparison', 'story': 'Requesty benchmark', 'quote': 'ahead of GPT-6.3 Astra and Gemini 4 Neon'}


def check(ctx):
    return ctx.require('requestyai', r'DeepSeek v4\.1 Flash.*beating Gemini 4 Neon.*including 6\.3 Astra', note='Vendor-reported comparison; the post shortens the build name.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
