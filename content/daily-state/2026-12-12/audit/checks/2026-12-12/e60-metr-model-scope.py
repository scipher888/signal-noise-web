import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-metr-model-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR case studies', 'quote': 'Testing 2026 models up to Fable 5.2, GPT-6 Astra, and Gemini 4 Neon'}


def check(ctx):
    return ctx.require('metr', r'Our findings are on 2026 public frontier models only, up to Fable 5\.2, GPT-6 Astra, and Gemini 4 Neon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
