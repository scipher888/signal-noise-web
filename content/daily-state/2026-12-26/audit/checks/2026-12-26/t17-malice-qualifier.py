import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-malice-qualifier', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR control report', 'quote': 'assumed malicious intent'}


def check(ctx):
    q = ctx.find('metr2', r'just assume that agents will sometimes try to create RIDs \(for any reason\)')
    return ctx.fail('metr2', q, 'For any reason is broader than specifically malicious intent.') if q else ctx.need('metr2', None, 'Verify the assumed motive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
