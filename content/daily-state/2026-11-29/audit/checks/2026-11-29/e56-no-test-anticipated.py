import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-no-test-anticipated', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AISI registry incident', 'quote': 'a failure no synthetic test had anticipated'}


def check(ctx):
    return ctx.support_or_contradict('uk2', r'^(?:No synthetic test|No attack policy) had anticipated this', r'As far as we are aware, no attack policy had reproduced this behaviour in advance', 'No known prior reproduction is narrower than an absolute claim of no anticipation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
