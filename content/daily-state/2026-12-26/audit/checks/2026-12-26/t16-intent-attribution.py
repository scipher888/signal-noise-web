import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-intent-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR control report', 'quote': 'METR assumed malicious intent'}


def check(ctx):
    q = ctx.find('metr2', r'agents may try to create RIDs for benign reasons')
    return ctx.fail('metr2', q, 'METR assumes attempts or motivation, not necessarily malicious intent.') if q else ctx.need('metr2', None, 'Verify METR’s scope assumption.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
