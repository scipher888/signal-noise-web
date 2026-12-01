import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-developer-concerns', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Truss', 'quote': 'developers noted models may need fine-tuning and flawed contracts still yield verified bugs'}


def check(ctx):
    q = ctx.find('btaylor2', r'Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first')
    if q and ctx.find('btaylor2', r'A subtly wrong spec gives you a verified bug'):
        return ctx.need('btaylor2', q, 'Both concerns appear in replies; the snapshot does not verify the commenters’ professional attribution as developers.')
    return ctx.need('btaylor2', q, 'Verify both concerns and the attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
