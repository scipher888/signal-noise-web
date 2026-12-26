import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-frontier-inference', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ling-3.3-flash', 'quote': 'jumping from self-reported gains over an older sibling to claiming victory over frontier rivals rests on shaky ground'}


def check(ctx):
    return ctx.need('0x0sojalsec', ctx.find('0x0sojalsec', r'frontier superiority claim is poster-attributed, not independently verified'), 'The verification caveat is factual; the evaluation is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
