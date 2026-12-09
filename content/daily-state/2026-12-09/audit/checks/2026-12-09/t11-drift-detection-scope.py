import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-drift-detection-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'LangSmith white paper', 'quote': 'do not easily catch slow memory or harness drift'}


def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'Without observing what they actually do in production, you cannot tell whether an agent is improving over time or quietly regressing'), 'The paper distinguishes governance from observability; applying that distinction to ease of detecting both memory and harness drift is an inference.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
