import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-patch-months', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR control report', 'quote': 'Anthropic ship November and December patches under a no-veto publication contract'}


def check(ctx):
    return ctx.require('metr2', r'Some mitigations were added in November', r'D&R detections for inference persistence patterns were added in early December', r'Under our embedded evaluation contract, Anthropic could not veto publication', note='November mitigations and December detection additions are documented; this does not mean full fixes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
