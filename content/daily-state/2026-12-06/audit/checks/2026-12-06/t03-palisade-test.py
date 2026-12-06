import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-palisade-test', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI self-replication', 'quote': "Palisade Research's lab self-replication test"}


def check(ctx):
    return ctx.require('framing', r'Palisade Research.s (?:lab )?self[- ]replication (?:test|benchmark)', note='The scan names both Palisade and RepliBench but does not identify which test produced the quoted scores.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
