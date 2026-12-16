import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-trial-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'GPT-6 Cyber NGINX test', 'quote': 'in every trial'}


def check(ctx):
    return ctx.require('dynamic', r'In our tests against an NGINX HTTP/2 vulnerability, GPT.6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed')


if __name__ == '__main__':
    run_cli(CLAIM, check)
