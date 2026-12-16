import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-hardcoded-failure', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'GPT-6 Cyber NGINX test', 'quote': 'hardcoded scripts failed'}


def check(ctx):
    q = ctx.find('dynamic', r'On our Rocky Linux test server under heavy load, the hardcoded exploit stopped in every run we observed')
    return ctx.fail('dynamic', q, 'The report documents repeated failures of one hardcoded exploit, not multiple scripts.') if q else ctx.need('dynamic', None, 'Verify number of scripts and test conditions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
