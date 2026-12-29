import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-license-generalization', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Foldseek and Claude', 'quote': 'Permissive licenses allow commercial discovery'}


def check(ctx):
    q = ctx.find('steinegger', r'Foldseek is released under the GPL-3\.0 licence, which permits commercial use')
    return ctx.fail('steinegger', q, 'The Foldseek example is GPL-3.0, a copyleft license; the source supports commercial use under that license, not its characterization as permissive.') if q else ctx.need('steinegger', None, 'Need the license wording and intended scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
