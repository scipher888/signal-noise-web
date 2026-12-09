import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-acknowledges-drift-limit', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'LangSmith white paper', 'quote': 'acknowledging these controls do not easily catch slow memory or harness drift'}


def check(ctx):
    q = ctx.find('langchain', r'Observing its multi-day traces and delayed outcomes tells you whether its evolving memory is driving real progress or quiet drift')
    if q: return ctx.fail('langchain', q, 'The paper says observability reveals quiet memory drift; it does not explicitly acknowledge the claimed detection limitation for those controls and both forms of drift.')
    return ctx.need('langchain', None, 'Need an explicit attribution to LangChain covering the named controls and both kinds of drift.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
