import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-naam-export-argument', 'artifact': 'episode', 'type': 'attribution', 'story': 'Chip export controls', 'quote': 'Ramez Naam made a parallel point on X, arguing export bans delay China briefly while accelerating domestic substitution'}


def check(ctx):
    q = ctx.find('ramez', r'whole heartedly agree with these key points that Alvin makes')
    if q and ctx.absent('ramez', r'export (?:bans|controls).*substitution'):
        return ctx.fail('ramez', q, 'The supplied post endorses Graylin’s points but does not make the specific export-ban and substitution argument attributed to it.')
    return ctx.need('ramez', q, 'Verify the specific attribution in the original thread.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
