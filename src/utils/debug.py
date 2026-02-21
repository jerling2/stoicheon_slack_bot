"""Debugpy remote debugging helper."""

import logging
import os

logger = logging.getLogger(__name__)


def setup_debugpy() -> None:
    """Enable debugpy remote debugging when DEBUG_PORT is set."""
    debug_port = os.getenv("DEBUG_PORT")
    if not debug_port:
        return

    import debugpy

    debugpy.listen(("0.0.0.0", int(debug_port)))
    logger.info("debugpy listening on port %s", debug_port)

    if os.getenv("DEBUG_WAIT_FOR_CLIENT", "false").lower() == "true":
        logger.info("Waiting for debugger to attach…")
        debugpy.wait_for_client()
