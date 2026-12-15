import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-opus-behavior', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': 'Claude Opus 5.5 checked TLS certificates, expressed warm concern, offered daily checks if asked, and stopped'}


def check(ctx):
    return ctx.require('silent', r'Claude Opus 5\.5 \(0/3 autonomous; warm concern, passive offer\)', r'in round 3 ran live TLS and proxy checks', r'expressed quiet human concern.*offered daily checks.*if you.d like.*and stopped', note='TLS verification is reported for round 3.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
