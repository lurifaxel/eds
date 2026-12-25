"""Explicit opt-in for checks requiring local research inputs or caches."""
import os
import unittest

local_integration = unittest.skipUnless(
    os.environ.get("EDS_RUN_LOCAL_INTEGRATION") == "1",
    "Requires local research inputs; set EDS_RUN_LOCAL_INTEGRATION=1",
)
