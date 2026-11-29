import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-study-publication', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI monitor study', 'quote': "a case study published November 23rd by the United Kingdom's own AI Security Institute"}


def check(ctx):
    return ctx.require('uk2', r'Nov 23, 2026', r'Our case study reveals', r'The AI Security Institute is a research organisation within the Department of Science, Innovation and Technology')


if __name__ == '__main__':
    run_cli(CLAIM, check)
