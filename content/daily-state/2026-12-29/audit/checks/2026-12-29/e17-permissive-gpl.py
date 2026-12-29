import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-permissive-gpl', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Foldseek and Claude', 'quote': 'its permissive GPL three license'}


def check(ctx):
    q = ctx.find('steinegger', r'Foldseek is released under the GPL-3\.0 licence, which permits commercial use')
    return ctx.fail('steinegger', q, 'GPL-3.0 is copyleft; commercial use is permitted, but permissive is the wrong license classification.') if q else ctx.need('steinegger', None, 'Need the named license and its terms.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
