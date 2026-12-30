import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e138-months-of-drafting', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude constitution', 'quote': 'major constitutional revisions reflect months of internal drafting'}


def check(ctx):
    return ctx.require('claude', r'Joe Carlsmith led the writing and revision of the December 2026 version', r'(?:months of|spent .* months).*drafting', note='Seeing January and December versions does not establish drafting duration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
