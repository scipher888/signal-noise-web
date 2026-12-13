import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-understanding-pace', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI math manuscripts', 'quote': 'machine proofs settle open questions faster than humans can absorb why they are true'}


def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'In the next two years expect math to race ahead of human comprehension'), 'The source predicts a gap; it does not measure the claimed difference in pace.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
