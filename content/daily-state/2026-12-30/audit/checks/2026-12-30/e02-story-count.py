import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-story-count', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': "Today's feeds center on four stories"}


def check(ctx):
    titles = [r'STORY: Google DeepMind Exfiltration', r'STORY: Anthropic Privacy, Telemetry', r'STORY: Anthropic Claude Constitution', r'STORY: Jeff Dean Launches']
    return ctx.require('framing', *titles, note='Four distinct story headings in the supplied scan.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
