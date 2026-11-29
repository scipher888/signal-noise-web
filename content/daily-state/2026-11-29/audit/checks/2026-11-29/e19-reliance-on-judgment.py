import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-reliance-on-judgment', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic audit', 'quote': "forcing outsiders to rely on the evaluators' judgment rather than the underlying data"}


def check(ctx):
    return ctx.require('uk', r'METR says the public has to rely on the evaluators. judgment more than would be ideal because Anthropic redacted most of the evidence')


if __name__ == '__main__':
    run_cli(CLAIM, check)
