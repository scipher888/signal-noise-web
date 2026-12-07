import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-frontier-models', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Freehand', 'quote': 'GPT-6-astra, Claude Opus 5.5, and Gemini 4 Carbon'}


def check(ctx):
    return ctx.require('freehand', r'We evaluate GPT-6-astra and Claude Opus 5\.5 across five cross-domain benchmarks, plus Gemini 4 Carbon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
