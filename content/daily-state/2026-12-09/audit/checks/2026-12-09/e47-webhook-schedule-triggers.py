import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-webhook-schedule-triggers', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': 'trigger themselves from webhooks and schedules'}


def check(ctx):
    q = ctx.find('langchain', r'External events, like a Slack message, a GitHub webhook, or a finished subagent, call this same API to start work')
    if q: return ctx.fail('langchain', q, 'The webhook starts the run externally; self-scheduling is a separate mechanism.')
    return ctx.need('langchain', None, 'Need to distinguish external webhooks from self-scheduling.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
