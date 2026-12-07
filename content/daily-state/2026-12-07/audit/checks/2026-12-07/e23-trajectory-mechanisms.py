import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-trajectory-mechanisms', 'artifact': 'episode', 'type': 'comparison', 'story': 'Freehand', 'quote': 'Writing custom scripts instead of polling fixed terminals and pruning finished subtasks cut wasted turns.'}


def check(ctx):
    q = ctx.find('freehand', r'it writes task-specific scripts instead of chaining tool calls, waits instead of polling, and prunes its context at subtask boundaries')
    return ctx.need('freehand', q, 'The source separates scripting from waiting instead of polling; assess the combined causal claim about turns.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
