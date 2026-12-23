import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-trust-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude science backlash', 'quote': 'filing patent applications on eight Claude-generated biology conjectures before university labs touch a bench undermines the trust collaborative science requires'}


def check(ctx):
    return ctx.need('r0ck3t23', ctx.find('r0ck3t23', r'Before a single university lab touched a bench.*patent applications covering 8'), 'The effect on trust is an opinion; the factual premise is an allegation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
