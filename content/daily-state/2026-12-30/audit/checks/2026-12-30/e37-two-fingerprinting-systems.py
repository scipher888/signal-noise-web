import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-two-fingerprinting-systems', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic telemetry and retention', 'quote': 'two other fingerprinting systems, Sift and Glistening Summit'}


def check(ctx):
    return ctx.require('gocacheme', r'two more device fingerprinting systems in Claude Desktop, Sift and Glistening Summit', note='Unverified local report.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
