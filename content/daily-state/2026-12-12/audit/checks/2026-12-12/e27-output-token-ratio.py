import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-output-token-ratio', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra benchmarks', 'quote': 'using roughly six times fewer output tokens'}


def check(ctx):
    return ctx.require('gpt2', r'At max it costs \$6\.13 per Intelligence Index task against \$26\.54 for Claude Fable 5\.2, and uses ~6x fewer output tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
