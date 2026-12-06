import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-kokotajlo-forecast', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI timelines', 'quote': 'Kokotajlo puts the odds above fifty percent that automated AI research sparks a rapid takeoff before 2029, possibly next year.'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*forecasts and strategic claims remain unverified opinions'), 'The transcript is needed to verify the speaker, event definition, threshold, deadline, and next-year qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
