import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-patched-target', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'GPT-6 Cyber NGINX test', 'quote': 'against a patched NGINX bug'}


def check(ctx):
    q = ctx.find('dynamic', r'F5 released fixes for NGINX Open Source in versions 1\.31\.9 and 1\.30\.7')
    return ctx.need('dynamic', q, 'The bug has released fixes; the source does not establish that the test ran against a fixed build. Human review should resolve the wording.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
