import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-logged-out', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms', 'quote': 'logged-out sessions still grant full training rights'}


def check(ctx):
    return ctx.support_or_contradict('grok5', r'without logging in, you always grant us full rights.*model training', r'Where available, you may access our Service without logging in; when doing so, where permitted, you grant us full rights.*model training purposes', 'The grant is qualified by availability and permission.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
