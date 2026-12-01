import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-count-of-catches', 'artifact': 'episode', 'type': 'number', 'story': 'Truss', 'quote': 'two real catches'}


def check(ctx):
    q = ctx.find('btaylor2', r'Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first')
    if q and ctx.find('btaylor2', r'A subtly wrong spec gives you a verified bug'):
        return ctx.need('btaylor2', q, 'Two distinct concerns are identifiable, but the first is an open question, not a demonstrated problem.')
    return ctx.need('btaylor2', q, 'Verify that both of the selected concerns appear in the replies.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
