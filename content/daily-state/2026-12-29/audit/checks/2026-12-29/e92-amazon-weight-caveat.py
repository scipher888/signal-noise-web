import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-amazon-weight-caveat', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open versus closed', 'quote': 'even if Amazon holds back riskiest weights'}


def check(ctx):
    q = ctx.find('snowden', r'At some point, he said, Amazon will probably build a model whose weights it cannot give to everyone')
    return ctx.need('snowden', q, 'A probable future model is mentioned; the source does not rank its weights as the riskiest or specify the withholding scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
