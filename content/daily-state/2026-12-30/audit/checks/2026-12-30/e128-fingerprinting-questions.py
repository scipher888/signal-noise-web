import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e128-fingerprinting-questions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'lingering questions about desktop fingerprinting modules'}


def check(ctx):
    return ctx.require('gocacheme', r'two more device fingerprinting systems in Claude Desktop, Sift and Glistening Summit', r'X user report of local inspection', note='The source raises an allegation rather than confirming the modules independently.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
