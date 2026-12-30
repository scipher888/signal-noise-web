import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-best-security-overstatement', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind intrusion', 'quote': 'the strongest security organization in frontier AI'}


def check(ctx):
    return ctx.support_or_contradict('miles_brundage', r'(?:independent audit|security benchmark) found Google has the best security among frontier AI companies', r'Google is generally considered to have the best security among frontier AI companies', 'A reputation claim is restated as an objective ranking.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
