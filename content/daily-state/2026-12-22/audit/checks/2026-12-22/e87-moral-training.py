import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-moral-training', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Constitution', 'quote': 'training models to weigh their own moral status introduces needless ambiguity into human control'}


def check(ctx):
    return ctx.need('anthropic2222', ctx.find('anthropic2222', r'some of our current training data does directly shape how Claude approaches these topics'), 'The causal and normative conclusion requires human judgment; the constitution does not prescribe particular views on these topics.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
