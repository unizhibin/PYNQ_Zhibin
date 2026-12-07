# Verify board-specific Python packages are importable on the host.

import importlib

from pynq.remote.selftest.control import CONTINUE


def run(ctx, res):
    if ctx.rf_board:
        for mod in ("xrfdc", "xrfclk"):
            try:
                # In remote mode these live in ``pynq.remote``. pynq only
                # aliases them to the top-level names when PYNQ_REMOTE_DEVICES
                # is set before ``import pynq``, but this selftest takes the
                # target from --ip and does not require that variable, so
                # check the host-side modules directly.
                importlib.import_module(f"pynq.remote.{mod}")
                res.ok(f"{mod} importable on host")
            except Exception as e:
                res.bad(f"{mod} not importable (RF board needs it host-side) -- {e!r}")
    else:
        res.ok("no board-specific host packages required")
    return CONTINUE
