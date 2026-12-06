import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-opus-pass-rate', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI self-replication', 'quote': "Claude Opus 4.6 passed Palisade Research's lab self-replication test 81 percent of the time"}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'TechCrunch reporting citing.*Palisade Research'), 'No supplied sentence links Opus 4.6 to an 81 percent pass rate on this specific lab test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
