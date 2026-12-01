import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-personal-swarm-project', 'artifact': 'episode', 'type': 'attribution', 'story': 'Organizational Agents', 'quote': 'He cites a personal project where twenty-five thousand agents organized themselves and wrote two and a half million lines of code without human turf battles'}


def check(ctx):
    q = ctx.find('mollick', r'In one project of mine, 25,000 agents coordinated with each other without any clear instructions')
    if q and ctx.find('mollick', r'They built an org chart on their own, broke into teams, and wrote 2\.5 million lines of code'):
        return ctx.fail('mollick', q, 'The project and figures match, but the essay does not report an absence of turf battles as a finding from that project.')
    return ctx.need('mollick', q, 'Verify the project details and distinguish them from the general coordination argument.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
