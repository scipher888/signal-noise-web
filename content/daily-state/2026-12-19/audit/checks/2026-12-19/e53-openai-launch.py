import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-openai-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Live-1.2', 'quote': 'OpenAI released GPT-Live-1.2'}


def check(ctx):
    return ctx.require('openai', r'We.re introducing GPT[-‑]Live[-‑]1\.2')


if __name__ == '__main__':
    run_cli(CLAIM, check)
