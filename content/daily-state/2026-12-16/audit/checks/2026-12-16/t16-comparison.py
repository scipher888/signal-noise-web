import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'GPT-6 Cyber NGINX test', 'quote': 'achieve remote code execution in every trial against a patched NGINX bug where hardcoded scripts failed'}


def check(ctx):
    q = ctx.find('dynamic', r'GPT.6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed')
    return ctx.need('dynamic', q, 'The reported comparison is against a vulnerable test target. Determine whether patched means a fix exists or the target was running it; only the former is supported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
