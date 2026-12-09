import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-audit-capability-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent Control Compared', 'quote': 'Letting those agents autonomously reshape their own habits and harnesses, however, is still running ahead of our ability to audit what they actually changed.'}


def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'Without observing what they actually do in production, you cannot tell whether an agent is improving over time or quietly regressing'), 'Whether autonomy exceeds current audit capability is an editorial assessment; the paper describes proposed harness PRs, not necessarily autonomous merges.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
