import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-fable-gap', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra benchmarks', 'quote': "just one point behind Anthropic's Claude Fable 5.2 at sixty-five"}


def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64, behind only Claude Fable 5\.2 \(65\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
