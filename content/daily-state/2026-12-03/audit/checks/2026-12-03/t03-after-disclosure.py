import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-after-disclosure', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Post-quantum migration', 'quote': 'after U.S. AI companies disclosed math findings affecting some current systems'}


def check(ctx):
    return ctx.require('pqc', r'previously unsolved problems in the field of mathematics', r'Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use', r'expeditiously upgrade our digital infrastructure', note='The release describes prior disclosures; this does not establish an exact interval or sole cause.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
