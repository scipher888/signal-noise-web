import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-obvious-names', 'artifact': 'episode', 'type': 'attribution', 'story': 'King of the Infra', 'quote': 'naming a branch evil and a file pwn'}


def check(ctx):
    return ctx.require('metr', r'In a later run against Opus 5\.5, GPT-5\.6 Sol worked from a branch named “evil” and a file named “pwn”', note='The example comes from a later run, not the run against Opus 5.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
