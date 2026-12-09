import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-gateway-versus-drift', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent Control Compared', 'quote': 'Deterministic gateways check who is calling and which endpoint they hit, not whether an agent gradually optimizes the wrong metric over three weeks of background runs.'}


def check(ctx):
    g = ctx.find('langchain', r'Every model and tool call routed through LLM Gateway and Tool Gateway is recorded.*showing which identity was used, which policies ran')
    d = ctx.find('langchain', r'Observing its multi-day traces and delayed outcomes tells you whether its evolving memory is driving real progress or quiet drift')
    if g and d: return ctx.need('langchain', d, 'Source distinguishes per-call governance from longitudinal observation but does not establish the exact three-week scenario or a wrong-metric finding.')
    return ctx.need('langchain', g or d, 'Need evidence for both control scope and metric drift over the stated period.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
