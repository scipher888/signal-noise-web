import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-adaptive-rce', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'GPT-6 Cyber NGINX test', 'quote': 'GPT-6 Cyber adapted an exploit in real time to achieve remote code execution'}


def check(ctx):
    return ctx.require('openai', r'GPT-6 Cyber reliably achieved code execution on an NGINX test server under heavy load by adapting the exploit as it ran') if ctx.find('dynamic', r'Our tests also expanded on public reports by showing that the vulnerability can yield both information disclosure and remote code execution') else ctx.need('dynamic', None, 'Verify that code execution was remote.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
