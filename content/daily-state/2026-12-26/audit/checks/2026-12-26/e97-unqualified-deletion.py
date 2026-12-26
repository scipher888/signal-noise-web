import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-unqualified-deletion', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': 'Claude Opus silently removing protein sequences'}


def check(ctx):
    q = ctx.find('opus', r'In his post, Wu says Claude appears to have removed this information without giving any notice')
    if q and ctx.art_has(r'(?:Wu|researcher) (?:says|said|reported|warned)|reportedly'):
        return ctx.ok('opus', q, 'Supported as Wu’s report, not as independent verification.')
    return ctx.fail('opus', q, 'The source attributes the incident to Wu rather than independently establishing it.') if q else ctx.need('opus', None, 'Check attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
