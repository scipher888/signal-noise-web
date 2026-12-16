import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-fixed-releases', 'artifact': 'takeaways', 'type': 'objection', 'story': 'GPT-6 Cyber NGINX test', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'F5 released fixes for CVE-2026-123007 in NGINX Open Source 1\.31\.9 and 1\.30\.7')
    if not q:
        return ctx.need('framing', None, 'Missing patch framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'CVE-2026-123007') and ctx.art_has(r'F5.{0,70}(?:fix|patch).{0,90}1\.31\.9.{0,30}1\.30\.7|patched by F5.{0,40}1\.31\.9.{0,30}1\.30\.7') else ctx.fail('framing', q, 'Name the F5 fixed releases separately from the test target.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
