import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-formal-notices', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'prompting formal notices to Anthropic and fraud vendor Sift'}


def check(ctx):
    q = ctx.find('tony_davis_x', r'Formal notices sent to Anthropic and Sift')
    if q and ctx.find('anthropic', r'Sift on its public Subprocessor List for "Fraud and abuse detection"'):
        return ctx.ok('tony_davis_x', q, 'Davis reports sending the notices in the same account; the cache README identifies Sift’s role.')
    return ctx.need('tony_davis_x', q, 'Verify recipients and Sift’s role.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
