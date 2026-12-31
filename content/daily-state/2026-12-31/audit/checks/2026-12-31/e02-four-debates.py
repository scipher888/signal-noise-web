import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-four-debates', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': "Today's feeds center on four debates"}


def check(ctx):
    return ctx.require('framing', r'^STORY: SpaceX and Tesla', r'^STORY: FBI Investigates Gemini', r'^STORY: Anthropic Faces Privacy', r'^STORY: Ramp \$1,000', note='Four topics in this scan, not a count of all topics across the feeds.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
