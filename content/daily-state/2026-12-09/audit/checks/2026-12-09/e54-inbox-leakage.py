import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-inbox-leakage', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': "so one person's inbox never leaks to teammates"}


def check(ctx):
    return ctx.require('langchain', r'In shared Slack channels they.re switched off, so one rep.s inbox never leaks to others in the thread', note='This is LangChain’s stated rationale for disabling those tools in the shared thread, not a guarantee against all possible inbox leaks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
