import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-denial-critique', 'artifact': 'episode', 'type': 'opinion', 'story': 'Amodei and Model 7', 'quote': 'You cannot tell a national audience that no internal model is too dangerous or unpredictable to release while your own safety report weakens six of eight claims and flags a plausible rogue internal deployment path'}


def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'Six out of eight arguments are now weaker than they were before'), 'Normative criticism; Zvi’s tally and the interview answer are separate claims.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
