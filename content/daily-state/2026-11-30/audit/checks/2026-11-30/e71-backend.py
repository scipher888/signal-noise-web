import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-backend', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Qwen Audio', 'quote': 'delegating reasoning and tool calls to a separate backend model without pausing the call'}


def check(ctx):
    return ctx.require('qwen', r'background model handles complex reasoning, task planning, and tool invocation', r'As tasks run in the background, the assistant can continue the conversation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
