import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-webdev-rank', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra benchmarks', 'quote': "Arena.ai's WebDev leaderboard puts Astra first"}


def check(ctx):
    return ctx.require('arena', r'GPT-6\.3 Astra \(Max\) is the new #1 in the Code Arena: WebDev', note='The ranked entry is the Max configuration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
