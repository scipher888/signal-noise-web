import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e129-exact-lock-in-anxiety', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'the exact lock-in anxiety Harrison Chase warned against'}


def check(ctx):
    return ctx.need('hwchase17', ctx.find('hwchase17', r'Building with a provider sdk.*fastest way to get locked in'), 'Chase warns about SDK dependence; whether the privacy incidents are the exact same concern is editorial inference.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
