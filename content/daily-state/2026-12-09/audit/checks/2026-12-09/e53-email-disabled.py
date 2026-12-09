import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-email-disabled', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': 'turning email tools completely off in shared Slack channels'}


def check(ctx):
    return ctx.require('langchain', r'Those email tools only work in a DM with the agent', r'In shared Slack channels they.re switched off')


if __name__ == '__main__':
    run_cli(CLAIM, check)
