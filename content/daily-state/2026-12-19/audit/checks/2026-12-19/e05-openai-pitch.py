import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-openai-pitch', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Live-1.2', 'quote': 'OpenAI shipping GPT-Live-1.2 with full-duplex video and phone screen sharing'}


def check(ctx):
    return ctx.require('openai', r'We.re introducing GPT[-‑]Live[-‑]1\.2.*native support for full-duplex video', r'share your phone screen with ChatGPT')


if __name__ == '__main__':
    run_cli(CLAIM, check)
