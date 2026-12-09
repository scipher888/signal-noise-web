import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-chatbot-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'LangChain Persistent Agents', 'quote': 'Unlike one-off chatbots, persistent agents pursue multi-day goals, trigger themselves from webhooks and schedules, compile past traces into memory files through periodic background dreaming jobs, and serve multiple people across Slack and web apps at once.'}


def check(ctx):
    q = ctx.find('langchain', r'External events, like a Slack message, a GitHub webhook, or a finished subagent, call this same API to start work')
    if q: return ctx.fail('langchain', q, 'Webhooks are external triggers, distinct from agent-created schedules; the compound claim conflates them and presents optional dreaming as universal.')
    return ctx.need('langchain', None, 'Check the chatbot comparison and all four capability qualifiers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
