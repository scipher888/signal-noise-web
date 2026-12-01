import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-disruptive-quadrants', 'artifact': 'episode', 'type': 'attribution', 'story': 'Organizational Agents', 'quote': "Mollick's disruptive quadrants hand whole workstreams to agent swarms or wire data into an organizational operating system"}


def check(ctx):
    return ctx.require('mollick', r'the top right box in the chart, treats AI as an entity and hands it whole blocks of work', r'you commission a project from a team of agents', r'Here the AI is a tool again, but the tool is the organization.s operating system', r'Everything in the company is wired into a few very smart models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
