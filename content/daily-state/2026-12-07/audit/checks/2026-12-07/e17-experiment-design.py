import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-experiment-design', 'artifact': 'episode', 'type': 'number', 'story': 'Freehand', 'quote': 'eleven settings spanning five benchmarks and three frontier models'}


def check(ctx):
    return ctx.require('freehand', r'We evaluate GPT-6-astra and Claude Opus 5\.5 across five cross-domain benchmarks, plus Gemini 4 Carbon on Terminal-Bench 4 \(11 model[–-]benchmark settings')


if __name__ == '__main__':
    run_cli(CLAIM, check)
