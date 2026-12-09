import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-persistent-multi-user', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'LangSmith white paper', 'quote': 'persistent multi-user agents'}


def check(ctx):
    return ctx.require('langchain', r'Persistent agents serve many people across surfaces like Slack and email')


if __name__ == '__main__':
    run_cli(CLAIM, check)
