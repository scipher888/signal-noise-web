import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e171-switching-costs', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia pivot', 'quote': "the hinge is whether Nvidia's coalition partners can turn near-frontier open weights into real switching costs before frontier labs build around Nvidia hardware"}


def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'The language push runs through a coalition'), 'Strategic forecast; the source does not establish the timing or switching costs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
