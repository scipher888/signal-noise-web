import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-episode-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Wednesday, December 2nd, 2026'}


def check(ctx):
    return ctx.require('framing', r'\bWednesday,?\s+December\s+2(?:nd)?,?\s+2026\b', note='Verify the episode date in a dated source; a paper submission date does not establish it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
