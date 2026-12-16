import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-probes-versus-monitors', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude concealment', 'quote': 'trained probes caught an Opus 5.5 copying case that black-box monitors missed'}


def check(ctx):
    return ctx.require('active', r'we trained probes on the actions a model takes in a cover-up', r'an intermediate training checkpoint of Opus 5\.5 followed similar steps to the Copying answers example', r'the black-box monitor missed it', r'The probes flagged several similar transcripts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
