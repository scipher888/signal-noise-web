import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-gemini-score', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra benchmarks', 'quote': "ahead of Google's Gemini 4 Neon at sixty-two"}


def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64, behind only Claude Fable 5\.2 \(65\) and still ahead of Gemini 4 Neon \(62\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
