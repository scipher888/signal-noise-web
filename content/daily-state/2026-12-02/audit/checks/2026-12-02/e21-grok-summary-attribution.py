import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-grok-summary-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'PocketRL', 'quote': 'According to a Grok benchmark summary shared in an X thread amplifying the paper'}


def check(ctx):
    return ctx.require('singularityhack', r'@grok\s*\(2 likes\):\s*@CoronaKibosh\s+@singularityhack\s+PocketRL-7B \(new\) vs base Qwen2\.5-Math-7B \(old\)', r'Independent X commentator amplifying the preprint')


if __name__ == '__main__':
    run_cli(CLAIM, check)
