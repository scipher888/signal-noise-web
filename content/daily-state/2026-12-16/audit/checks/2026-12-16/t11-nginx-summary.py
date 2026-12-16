import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-nginx-summary', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'GPT-6 Cyber NGINX test', 'quote': 'OpenAI reports GPT-6 Cyber adapted an exploit in real time to achieve remote code execution in every trial against a patched NGINX bug where hardcoded scripts failed'}


def check(ctx):
    q = ctx.find('dynamic', r'F5 released fixes for NGINX Open Source in versions 1\.31\.9 and 1\.30\.7')
    p = ctx.find('dynamic', r'An agentic exploit for the same vulnerability using GPT.6 Cyber reached code execution in every run under the same conditions')
    return ctx.need('dynamic', q, 'Fixes were released, but neither sentence establishes that the tested build was patched. Clarify the meaning of patched.' if p else 'Verify the fixes and the trial results separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
