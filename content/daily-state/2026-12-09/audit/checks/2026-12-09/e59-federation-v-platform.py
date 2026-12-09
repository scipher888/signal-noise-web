import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-federation-v-platform', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent Control Compared', 'quote': 'open federation versus an all-in-one platform'}


def check(ctx):
    a = ctx.find('anthropic', r'WAG is an open standard, so any agent platform, MCP server or identity provider can adopt it')
    l = ctx.find('langchain', r'LangSmith Managed Agents tightly bundles the Deep Agents harness and the Agent Server runtime into one product')
    if a and l: return ctx.ok('langchain', l, 'Anthropic counterpart: ' + a + ' The contrast does not imply mutual exclusion.')
    return ctx.need('anthropic' if not a else 'langchain', None, 'Need evidence for both sides of the comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
